# Course 1 v2 Speaker Notes

Audience: IT and Computer Science students. Assume programming logic and basic systems vocabulary. Do not over-explain variables, browsers or servers.

Teaching promise: students understand how web/system data becomes a pandas DataFrame that is ready for the first supervised ML model.

## Slide 1: From web systems to DataFrames

Position the course for IT and CS students. They know computing basics, so the focus is connecting systems to Data Science practice.

## Slide 2: Where this session sits

Make the full course path explicit. Today is not a pandas deep dive; it is the bridge into modeling.

## Slide 3: Learning outcomes

Use this slide to set expectations. Students do not need laptops, but they should leave with correct vocabulary and workflow.

## Slide 4: The running case: churn

Keep churn as the anchor. Every technical idea should reconnect to this case.

## Slide 5: Data is produced by systems

This is important for CS students: datasets are usually extracts from operational systems, not magical files.

## Slide 6: HTTP, in one request

Do not teach the whole HTTP protocol. Focus on what matters for data ingestion.

## Slide 7: API data is contract data

Make the future deployment connection: their ML model will later become an API too.

## Slide 8: JSON maps well to Python

Ask students what the type of each value is. Then connect object keys to DataFrame columns.

## Slide 9: Not all useful data is API data

IT students may know these systems. The point is to see them as ingestion sources.

## Slide 10: Structured and semi-structured

Prepare them for the later RAG and LLM sessions without going deep yet.

## Slide 11: Python objects are the bridge

For CS students, keep this quick. The important link is dictionary keys becoming feature names.

## Slide 12: A library changes the level

Show how libraries create the professional workflow.

## Slide 13: DataFrame is the working unit

Students should start thinking in rows, columns, types and target.

## Slide 14: Load and inspect

Say each command as a question: what do rows look like, how big is it, what types do we have?

## Slide 15: Columns are assumptions

This slide is where you explain target and features before showing code.

## Slide 16: Target and features

Use X and y terminology now because it appears in Course 2.

## Slide 17: Data quality before modeling

Data leakage is important for CS students. Give a simple example: cancellation date predicts churn because it happens after churn.

## Slide 18: Minimal EDA for modeling

This respects your goal: not a data analysis course, but enough EDA to build models responsibly.

## Slide 19: Inspect churn directly

Explain why normalize matters. Accuracy can be misleading if one class dominates.

## Slide 20: From raw columns to model columns

This is the strongest bridge to Course 2. Do not implement all steps today, just explain the path.

## Slide 21: What not to do

This slide gives professional judgment. Students will remember it later.

## Slide 22: Live demo script

Keep the demo short. Avoid debugging live. The teaching goal is workflow, not pandas mastery.

## Slide 23: Explain every output

This slide solves the no-laptop problem. They learn to interpret outputs.

## Slide 24: Paper activity

Give them 3 to 5 minutes. Ask: target, useful features, risky columns, columns needing encoding.

## Slide 25: Expected correction

Correct them gently. Emphasize reasoning, not memorization.

## Slide 26: What a Data Scientist adds

This slide aligns with your course positioning: Data Scientist, not only data analyst.

## Slide 27: Bridge to Course 2

End by showing the exact vocabulary of the next lesson.

## Slide 28: Final takeaway

Close with confidence. This is the one sentence students should remember.
