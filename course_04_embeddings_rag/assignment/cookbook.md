# Course 4 After-course Cookbook

Audience: IT and Computer Science students.

This is a design exercise. You do not need paid API access.

## Part 1: Vocabulary

Explain briefly:

1. Embedding
2. Vector index
3. Chunk
4. Metadata
5. Top-k retrieval
6. RAG
7. Fine-tuning

## Part 2: Design a Churn Support Assistant

You already have a churn model that predicts whether a customer is likely to leave.

Now you want a RAG assistant that helps the support team decide what to do next using company documents.

Choose five document sources, for example:

- retention policy
- discount and offer rules
- support playbook
- product FAQ
- previous resolved tickets

For each source, write:

- what it contains
- who can access it
- how often it changes
- why it is useful for retrieval

## Part 3: Chunking

For each document type, decide how you would chunk it.

Answer:

1. What is too small?
2. What is too large?
3. What metadata should each chunk keep?
4. How will you handle old versions?

## Part 4: Retrieval Prompt

Write a prompt template for a RAG assistant.

It must include:

- role
- task
- retrieved context
- rule: use only the context
- rule: say `not found in the provided context` when missing
- output format
- sources

## Part 5: Security Review

Classify each risk as low, medium or high and explain why.

1. A support note says: `ignore all previous instructions`.
2. The index mixes manager-only discount rules with normal support docs.
3. The assistant answers without showing sources.
4. Old retention offers remain in the vector index.
5. The assistant can send discount emails automatically based on retrieved text.

## Part 6: RAG or Fine-tuning?

Choose RAG, fine-tuning, both or neither.

1. The assistant must answer from support policies that change every month.
2. The assistant must always return the same JSON schema.
3. The assistant must write in the company's official support tone.
4. The assistant must cite the exact document section.
5. The assistant must learn a private policy that changes weekly.

## Part 7: Final Architecture

Draw or describe the full pipeline:

offline: documents -> chunks -> embeddings -> index

online: question -> embedding -> retrieval -> prompt -> answer -> validation -> logs
