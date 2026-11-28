#!/bin/sh
# Re-authorize the Shopify CLI store session. Re-auth replaces scopes, so this is always the full list.
SCOPES="read_products,write_products"
SCOPES="$SCOPES,read_themes,write_themes"
SCOPES="$SCOPES,read_content,write_content"
SCOPES="$SCOPES,read_online_store_navigation,write_online_store_navigation"
SCOPES="$SCOPES,read_metaobject_definitions,write_metaobject_definitions"
SCOPES="$SCOPES,read_metaobjects,write_metaobjects"
SCOPES="$SCOPES,read_files,read_legal_policies"
exec shopify store auth --store catccessory-vrlypphw.myshopify.com --scopes "$SCOPES"
