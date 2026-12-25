# Semantic Document Search Engine

A small independent search engine for eight fictional workshops. It demonstrates lexical matching, a transparent toy semantic-vector approach, cosine similarity, vector-database record design, and pseudocode for OpenAI/Gemini embeddings.

## Requirements
- Python 3.9 or later
- No third-party packages required

## Run
From this folder:

```bash
python semantic_search.py
```

Example query: `how can I make websites usable for everyone`

Run tests:

```bash
python -m unittest -v test_semantic_search
```

## Dataset
`workshops.csv` contains eight fictional workshops. Each record has an ID, title, category, date, and description.

## 1. Lexical match vs semantic match
Example paraphrases:
- Workshop text: "Understand password safety, phishing attacks, secure networks, and basic threat prevention."
- Query: "protect accounts from fake messages"

A lexical method compares shared words. It may return a low score because "protect", "accounts", and "fake messages" do not exactly occur in the workshop text. A semantic model should recognize the related ideas of account safety and phishing even when the wording differs.

This project includes a simple lexical overlap baseline and a curated concept-vector demonstration. The concept vectors are deliberately small and explainable; they are not a trained language model or production embedding model.

## 2. Two-dimensional vector sketch
Use three illustrative points:
- A = (1, 0)
- B = (0.8, 0.2)
- C = (0, 1)

```text
y
1.0       C
          *
0.5
0.2          * B
0.0       * A
          0---------------- x
```

A and B are closest by Euclidean distance: sqrt((1-0.8)^2 + (0-0.2)^2) = sqrt(0.08) ≈ 0.283.
A and B also have the highest cosine similarity: (1×0.8 + 0×0.2)/(1×sqrt(0.68)) ≈ 0.970. C is perpendicular to A, so cosine similarity is 0.

## 3. Cosine similarity calculation
For vectors (1, 0) and (1, 1):

- Dot product = 1
- Magnitudes = 1 and sqrt(2)
- Cosine similarity = 1 / sqrt(2) ≈ **0.7071**

For (1, 0) and (0, 1):
- Dot product = 0
- Cosine similarity = **0.0000**

Therefore, (1, 1) is more similar in direction to (1, 0) than (0, 1) is.

## 4. Semantic search test queries
The test suite runs three relevant queries and one unrelated query:
1. "how can I make websites usable for everyone" → expected Designing Accessible Websites.
2. "put my app online using hosted cloud servers" → expected Cloud Deployment Workshop.
3. "learn to stop phishing and protect passwords" → expected Cybersecurity Essentials.
4. "banana smoothie recipe" → unrelated; should not be displayed as a confident match.

A simple display rule is to show a result only when its semantic score is at least 0.50. The unrelated query should be hidden or shown as "No confident match." (The test checks that its top score is below 0.50.)

## 5. OpenAI and Gemini embedding pseudocode

**Implementation note:** This project demonstrates OpenAI and Gemini embedding workflows using pseudocode only. It does not make live API calls or generate real OpenAI/Gemini embeddings. The working search engine uses manually curated concept vectors for educational purposes. The selected provider and model are recorded in the proposed index metadata.

```text
INDEXING:
  choose provider = OpenAI or Gemini
  for each workshop:
      text = title + category + description
      vector = provider.create_embedding(text)
      save record:
          id, title, category, date, description
          embedding = vector
          metadata.embedding_provider = provider_name
          metadata.embedding_model = exact_model_name
          metadata.embedding_dimension = length(vector)

QUERYING:
  load index metadata
  verify selected provider/model matches index metadata
  query_vector = same_provider.create_embedding(user_query)
  compare query_vector with stored vectors using cosine similarity
  sort by descending similarity
  return top results above a chosen threshold
```

Do not mix vectors from different embedding models in one index unless they are known to share the same vector space. Record the provider and exact model/version so the index can be reproduced.

## 6. Vector database record design

| Field | Storage | Reason |
|---|---|---|
| id | Metadata / primary key | Unique record identifier |
| title | Searchable text + metadata | Useful for keyword search and display |
| category | Metadata | Filtering by workshop type |
| date | Metadata | Date filtering and sorting |
| description | Searchable vector content | Main meaning-bearing text |
| embedding | Vector field | Similarity search |
| embedding_provider | Metadata | Records OpenAI/Gemini source |
| embedding_model | Metadata | Records exact model used |

For semantic indexing, combine title, category, and description into the text sent to the embedding model. Keep category and date as metadata so the search can filter without embedding them as the only source of truth.

## 7. Key observations
- Exact-word matching can miss a useful paraphrase.
- Cosine similarity compares direction and is useful for comparing embeddings.
- Metadata filters such as category and date should remain separate from the vector content.
- The included concept-vector method is a teaching approximation; a real deployment should use a consistent trained embedding model.

## Evaluation
See `evaluation.csv` for test cases and the actual results recorded after running the test suite.

## Actual test execution

Command: `python -m unittest -v test_semantic_search`

```text
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
test_cosine_calculation (test_semantic_search.SemanticSearchTests.test_cosine_calculation) ... ok
test_eight_fictional_workshops_have_required_fields (test_semantic_search.SemanticSearchTests.test_eight_fictional_workshops_have_required_fields) ... ok
test_lexical_paraphrase_gap_is_visible (test_semantic_search.SemanticSearchTests.test_lexical_paraphrase_gap_is_visible) ... ok
test_three_relevant_queries_return_expected_workshop (test_semantic_search.SemanticSearchTests.test_three_relevant_queries_return_expected_workshop) ... ok
test_unrelated_query_has_no_confident_match (test_semantic_search.SemanticSearchTests.test_unrelated_query_has_no_confident_match) ... ok

----------------------------------------------------------------------
Ran 5 tests in 0.003s

OK
```

Process exit code: **0**. Actual outcomes are recorded in `evaluation.csv`.
