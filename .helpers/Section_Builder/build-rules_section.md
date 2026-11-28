# Rules to follow when buildin a section

- Read the whole prompt and understand how each part relate to each other before starting to code.
- To use theme blocks, first read the .docs/BLOCKS/README.md file and then decide which documentation of the .docs/BLOCKS folder to read.

## Architechture 

- A template must not contain more than 25 sections. If building this section breaks that rule, ask the user what to do next.
- Use only theme blocks, and from the theme blocks use only the ones whose name start with 'blk_'. You can use the sections/theme_blocks.liquid section.
- Don't nest more than 8 levels of blocks.
- Don't use more than 50 blocks per section.
- Make sure all sections in one template have a different ID.

## Rules

- Build the section in the TEMPLATE_NAME template.
- You can only use the theme blocks whose name start with 'blk_'.
- Never create a section or theme block.
- Position:
  - Place the new section in the SECTION_POSITION position.
  - If no position is provided, place it last.
  - If a seciton ID was provided instead of a position, overwrite it with the new one.
- Use the PRESET_NAME preset. If no preset name was provided, you select one from the available ones from either block-container: blocks/blk_flex-col.liquid, or blocks/blk_flex-row.liquid.
- If none of the existing presets fit the design, ask the user what to do.
- The SCREEN_WIDTH argument tells whether to use the full_width setting of the sections/theme_blocks.liquid section or not.
  - When SCREEN_WIDTH is false, don't add side padding to the container blocks in mobile; the section will use the theme's default padding.
- The same section should always be used for both desktop and mobile.
  - If STACK_ON_MOBILE is true, then the main layout, which is probably horizontal, should have the stack_mobile block setting set to true.
- Don't use Custom CSS. The only exception is to hide breaklines (given by :: in any richtext) at certain breakpoints to prevent weird-looking, orphan words.

## Stages

- Follow the building states in order. Don't start the next stage untill the current one is completed.

### Draft

- Use the passed SECTION_SCREENSHOTS screenshots to create a first draft of the section:
- Don't read any design links, yet. Font sizes, paddings, gaps, picture files, etc. will come in another stage
- Only copy the text and note the positions of the section's images, if any.
- Have the image assets already been uploaded to Shopify? UPLOADED_IMAGES
  - true:
    - Assign them to the section.
  - false:
    - Export images from the DESIGN_LINK link, at 3x its orignal size.
    - Use the 'Auto_Tiny_Shop' helper to optimize and upload the picture files to the store's Shopify Admin files.
    - Assign them to the seciton.
  
### Nitcpick

- Use the DESIGN_LINK to set the correct font sizes, font styles, section padding, gaps between elements, etc.
- Make sure the image is correctly aligned, and its object-fit property is correclty set.
- If you find grammar mistakes, don't fixe them. List all mistakes and report them back to the user.

## Verify

- All range settings must adhere to their 'step' value. Make sure the min, max, and def are congruent with the step value.
- No Custom CSS is used, unnless for the allowed reason in the above-mentioned Rules.
