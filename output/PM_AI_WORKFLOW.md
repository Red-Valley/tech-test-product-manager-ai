## Executive Summary

This document outlines the collaborative, data-driven workflow engineered to take over management of "The Armory" storefront platform. By combining traditional Product Management frameworks (RICE Prioritization,Kano Model, Dependencies Sequencing, Cohort Retention evaluation, and Qualitative Feedback loops) with programmatic data analysis (Python/Pandas) and AI orchestration, this workflow establishes a highly repeatable, objective engine for strategic platform decisions.

##Tools Used

1. Gemini 3.5 Flash: Desk research and Context / Industry Concepts, Entities and Relationships.

2. Python / Pandas + VS Code: Data Pipeline Ingestion & Sanitization, Quantitative & Qualitative Feature Synthesis,
   Objective Roadmap Prioritization (RICE Framework) and Strategic Packaging & Executive Review.

3. Google Docs: Drafting initial insights, writing down notes and ideas.

4. Gemini 3.5 Flash + Claude Sonet 4.6: Sanity-checking, document structuring.

## What I am proud of...

1. Even though I am not particularly proud of a specific prompt, I do have the certainty that each time I write a prompt I write it using prompt engineering good practices such as:

- Set the context
- Explicitly define the input data
- Explicitly request my desired output
- Request Chain-of-thought process
- Include One-Shot or Multiple-shots
- Awareness about model Hallucination
- Awareness of context window / request

2. More than feeling proud about it, I did enjoy:

- The process of researching about the industry, common processes across Game Publishers and Storefront platforms
- The process of writing the Python script and visualizing my desired outcome.
- The process of drafting and defining metrics

## What AI Overlooked along the Process

1. Neither Gemini nor Claude didn't account for any sort of revenue, profitability or productivity data. That is why I found this as an opportunity to dig a bit deeper and ended up defining "Value Proxy" as productivity measurement.

2. Claude Sonet 4.6 was hallucinating about "Unit Economics" scoring in the "Four-Quadrant Classification System:

The old formula I was using to calculate "Unit Economics" score was divided by an arbitrary number (×10) that wasn't derived from any real data. It was essentially an AI guess. The result was that even the best tools in the catalog scored near zero, making the signal useless.
After some few iterations, I came up with a new formula that doesn't use a fixed number at all. It measures each tool against the catalog's average
