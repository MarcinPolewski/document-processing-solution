# Dockling - our tool for conversions to md - done

## Context and Problem Statement

We need to convert files/images to content that is easily embedable and digestable by LLMs. It would be nice if we would be able to automate convertions from such files to Markdown 

## Considered Options

* tesseract
    - This tool works well, but merely for scanning documents. It lacks features of spatial awareness, handling tables, sections etc. That is not sufficient for our case and would require quite a lot of processing afterwards
* unstructured.io
    - It was advertised nicely, as a tool that can extract text and categorize in appropriate types(content, heading..). Unforutnaly it didn't deliver, more complex tables weren't read propperly, heading/seconds were wrong, more funkig things like code also didn't work
* LlamaParse 
    - Main down side is that it is not self hosted and would require invesment on our side. Accorind to my research this would potnantially be a good option 
    - What's more, we would be relying on some externally hosted service which could cause compliance issues
* Azure Document Inteligence 
    - Same as above


## Decision Outcome

Chosen option: Dockling, because 
- can be self hosted(it's "free")
- delivers outcomes, that require minimal postprocessing 


### Consequences

* Good, because we do not have to pay 
* Good, because we are independent
* Good, because we achieve well performance of conversions
* Bad, We have another service to maintain, orchestrate..


