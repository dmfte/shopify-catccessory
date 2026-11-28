# Prompt to build template's section(s)

If there is more than one snippet (meaning, more than one secton to be built), use the build-rules_template.md prompt. Otherwise, use build-rules_section.md.

## Variables

### Definition

- TEMPLATE_NAME: the template the section will be built in.
- SECTION_POSITION: first, second, last, etc. | section_id
- PRESET_NAME: "Preset name" | Leave blank for AI agent to decide.
- SCREEN_WIDTH: boolean whether to use the full screen width or not. If false, the section will use theme's default page width.
- STACK_ON_MOBILE: boolean
- SECTION_SCREENSHOTS: relative path
- UPLOADED_IMAGES: boolean
- DESIGN_LINK: URL link in <>, from Figma, Claude, etc.

### Snippet

Copy this block once per section and fill it in:

```
TEMPLATE_NAME:
SECTION_POSITION:
PRESET_NAME:
SCREEN_WIDTH:
STACK_ON_MOBILE:
SECTION_SCREENSHOTS:
UPLOADED_IMAGES:
DESIGN_LINK:
```

## Secion 01

TEMPLATE_NAME: page.contact-us.json
SECTION_POSITION: replace the first one
PRESET_NAME: "Image and text split"
SCREEN_WIDTH: false
STACK_ON_MOBILE: true
SECTION_SCREENSHOTS: ".temp/contact-us/Contact Us - hero.png", ".temp/contact-us/Contact Us · Mobile - hero.png"
UPLOADED_IMAGES: false
DESIGN_LINK: <https://claude.ai/artifact/NMSvBhRMo19fbfZuTPS8BJ>