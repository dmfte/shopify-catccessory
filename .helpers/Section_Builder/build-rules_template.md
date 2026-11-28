# Rules to follow when building multiple sections

## Architechture 

- A template must not contain more than 25 sections. If building the sections in this prompt breaks that rule, ask the user what to do next.
- Use only the sections/theme_blocks.liquid section, which is designed to use theme blocks. From the theme blocks use only the ones whose name start with 'blk_'.
- Make sure all sections in one template have a different ID.


## Prep

- Before dispatching any builder agents, the orchestrator should read all the SECTION_SCREENSHOTS screenshots that belong to the same template. Don't assign this task to a sub-agent.
- The orcestrator should take note of any picture used more than once across all the sections (like icons from a list, logos, etc.), so it can be reused instead of uploading it twice.
- The orchestrator should extract all images from the passed DESIGN_LINK. Extract them at 3x.
- Optimize and upload each picture to the store's Shopify Admin files using the 'Auto_Tiny_Shop' helper. Keep a list of the name of each already-uploaded file, as Shopify might change the name (i.e. turning each blank space into an underscore). This list will be used later in the Building stage. Map the least to each section.


## Building

- Dispatch one agent per section to start building.
- Orchestrator should decide how many agents at the same time to dispatch.
- Each agent should follow the .helpers/Section_Builder/build-rules_section.md prompt.
- Share with each agent the corresponding snippet the user provided and image list information.
- If the image assets for a spcific section has already been uploaded, set the UPLOADED_IMAGES variable in that snippet to true.