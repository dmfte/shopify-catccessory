#!/usr/bin/env python3
"""Create the store's custom data model from model.json. Safe to re-run: existing definitions are skipped.

    python3 setup.py            preview only, reads the store and writes nothing
    python3 setup.py --apply    create what is missing
    python3 setup.py --entries  with --apply, also create or update the entries listed in model.json
    --skip-metaobjects          leave out everything that needs the metaobject scopes

Store access goes through `shopify store execute`, so run it only inside /shop-catccessory.
Scopes are listed in .docs/DATA-MODEL.md.
"""
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
STORE = "catccessory-vrlypphw.myshopify.com"
APPLY = "--apply" in sys.argv
ENTRIES = "--entries" in sys.argv
SKIP = "--skip-metaobjects" in sys.argv
MODEL = json.loads((HERE / "model.json").read_text())
failures = []


def run(name, variables=None, write=False):
    command = ["shopify", "store", "execute", "-s", STORE, "-j", "--query-file", str(HERE / "graphql" / f"{name}.graphql")]
    if variables is not None:
        command += ["-v", json.dumps(variables)]
    if write:
        command.append("--allow-mutations")
    result = subprocess.run(command, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if result.returncode != 0:
        sys.exit(f"{name} failed:\n{result.stderr or result.stdout}")
    data = json.loads(result.stdout)
    return data.get("data", data)


def mutate(label, name, variables):
    if not APPLY:
        print(f"would create  {label}")
        return None
    payload = next(iter(run(name, variables, write=True).values()))
    if payload["userErrors"]:
        failures.append(label)
        print(f"FAILED        {label}: {payload['userErrors']}")
        return None
    print(f"created       {label}")
    return payload


def metaobject_definition(spec):
    fields = []
    for key, name, field_type, required in spec["fields"]:
        field = {"key": key, "name": name, "type": field_type, "required": required}
        if field_type == "rating":
            field["validations"] = [{"name": "scale_min", "value": "1.0"}, {"name": "scale_max", "value": "5.0"}]
        if field_type == "file_reference":
            field["validations"] = [{"name": "file_type_options", "value": '["Image"]'}]
        fields.append(field)
    definition = {
        "type": spec["type"],
        "name": spec["name"],
        "displayNameKey": spec["displayNameKey"],
        "fieldDefinitions": fields,
        "access": {"storefront": "PUBLIC_READ"},
        "capabilities": {"publishable": {"enabled": True}},
    }
    if spec.get("page"):
        definition["capabilities"]["onlineStore"] = {"enabled": True, "data": {"urlHandle": spec["page"]}}
        definition["capabilities"]["renderable"] = {"enabled": True, "data": {"metaTitleKey": spec["displayNameKey"]}}
    return definition


state = run("current_state")
ids = {node["type"]: node["id"] for node in state["metaobjectDefinitions"]["nodes"]}
existing = {
    (owner.upper(), node["namespace"], node["key"])
    for owner in ("product", "collection", "article")
    for node in state[owner]["nodes"]
}

for spec in [] if SKIP else MODEL["metaobjects"]:
    if spec["type"] in ids:
        print(f"exists        metaobject {spec['type']}")
        continue
    payload = mutate(f"metaobject {spec['type']}", "metaobject_definition_create", {"definition": metaobject_definition(spec)})
    if payload:
        ids[spec["type"]] = payload["metaobjectDefinition"]["id"]

for owner, namespace, key, name, field_type, *reference in MODEL["metafields"]:
    label = f"metafield {owner.lower()} {namespace}.{key}"
    if (owner, namespace, key) in existing:
        print(f"exists        {label}")
        continue
    if reference and SKIP:
        print(f"skipped       {label}")
        continue
    definition = {
        "ownerType": owner,
        "namespace": namespace,
        "key": key,
        "name": name,
        "type": field_type,
        "pin": True,
        "access": {"storefront": "PUBLIC_READ"},
    }
    if reference:
        if APPLY and reference[0] not in ids:
            failures.append(label)
            print(f"FAILED        {label}: metaobject {reference[0]} does not exist")
            continue
        definition["validations"] = [{"name": "metaobject_definition_id", "value": ids.get(reference[0], "")}]
    if field_type == "file_reference":
        definition["validations"] = [{"name": "file_type_options", "value": '["Image"]'}]
    mutate(label, "metafield_definition_create", {"definition": definition})

for owner, namespace, key in MODEL["standard_metafields"]:
    label = f"standard metafield {owner.lower()} {namespace}.{key}"
    if (owner, namespace, key) in existing:
        print(f"exists        {label}")
        continue
    mutate(label, "standard_metafield_definition_enable", {"ownerType": owner, "namespace": namespace, "key": key})

if not SKIP and (ENTRIES or not APPLY):
    for entry in MODEL["entries"]:
        fields = []
        for key, value in entry["fields"].items():
            if value.startswith("file:"):
                nodes = run("files_by_name", {"query": f"filename:{value[5:]}*"})["files"]["nodes"]
                if not nodes:
                    print(f"no file       {value[5:]} (the image stays empty)")
                    continue
                value = nodes[0]["id"]
            fields.append({"key": key, "value": value})
        mutate(
            f"entry {entry['type']}/{entry['handle']}",
            "metaobject_upsert",
            {
                "handle": {"type": entry["type"], "handle": entry["handle"]},
                "metaobject": {"fields": fields, "capabilities": {"publishable": {"status": "ACTIVE"}}},
            },
        )

if failures:
    sys.exit(f"{len(failures)} item(s) failed: {', '.join(failures)}")
if not APPLY:
    print("\nPreview only. Re-run with --apply to write.")
