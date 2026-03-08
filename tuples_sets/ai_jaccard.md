
# AI Jaccard Similarity Task

## Prompt Used

"Write a Python function that calculates the Jaccard similarity between two sets of strings. Explain what Jaccard similarity is and where it is used in industry."

## AI Output

Jaccard similarity measures how similar two sets are.
It is calculated as:

J(A,B) = |A ∩ B| / |A ∪ B|

Python implementation:

def jaccard_similarity(set_a, set_b):
    if not set_a and not set_b:
        return 1.0
    return len(set_a & set_b) / len(set_a | set_b)

## Test

set_a = {'python','java','sql'}
set_b = {'python','sql','docker','aws'}

print(jaccard_similarity(set_a,set_b))

Intersection = {'python','sql'} = 2
Union = {'python','java','sql','docker','aws'} = 5

Result = 2/5 = 0.4

## Edge Case

Handles empty sets:
If both sets are empty → similarity = 1.

## Industry Usage

Jaccard similarity is widely used in industry for measuring similarity between datasets.

Examples:
• Recommendation systems (users with similar interests)
• NLP document similarity
• Plagiarism detection systems
• Duplicate record detection in databases
