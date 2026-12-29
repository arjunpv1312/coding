# Coding Notes, DSA & AI Engineering

![Python](https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white)
![DSA Tracked](https://img.shields.io/badge/DSA%20Tracked-43%20Unique%20Problems-2ea44f)
![AI Engineering](https://img.shields.io/badge/AI%20Topics-4%20Completed-8957e5)

A personal, living study repository documenting **Data Structures & Algorithms (DSA)** in Python, reusable problem-solving patterns, **Python fundamentals**, and **AI Engineering** fundamentals.

---

## Repository Structure

| File | Description |
| --- | --- |
| [`DSA_NOTES.md`](./DSA_NOTES.md) | Structured problem notes with pattern tags, step-by-step intuition, time/space complexity, and a constraint-analysis cheat sheet. |
| [`DSA Pattern Tracker.txt`](./DSA%20Pattern%20Tracker.txt) | Numbered index mapping each practiced problem to its primary algorithmic pattern and review status. |
| [`dsa_code_archive.py`](./dsa_code_archive.py) | Archive of solved LeetCode snippets in Python organized by `# LeetCode <id> - <title>` headers. |
| [`AI_ENGINEER_TRACKER.md`](./AI_ENGINEER_TRACKER.md) | Progress log covering AI Engineering topics, completion status, self-assessment scores, concepts learned, and study resources. |
| [`py note.py`](./py%20note.py) | Early Python fundamentals (conditionals, loops, star/diamond patterns, basic sorting, list/string exercises, ASCII table, and string methods reference). |
| `python.py` *(gitignored)* | Local scratchpad used for active problem solving before notes and solutions are archived. |

---

## Progress Snapshot

| Area | Current Status |
| --- | --- |
| **DSA Pattern Tracker** | 44 entries (43 unique problems — *Best Time to Buy and Sell Stock* is logged twice under `#4` and `#21`); 1 flagged for review (*Median of Two Sorted Arrays*) |
| **DSA Concept Notes** | 38 problem write-ups + 1 constraint analysis cheat sheet |
| **DSA Code Archive** | 28 LeetCode solution snippets |
| **AI Engineering Tracker** | 4 topics completed (8.3 / 10 average score) |
| **Python Fundamentals** | 1 commented practice & string-methods reference file |

---

## DSA Pattern Coverage

All 43 unique problems currently tracked in [`DSA Pattern Tracker.txt`](./DSA%20Pattern%20Tracker.txt), grouped by primary pattern:

- **Arrays, Hashing & Prefix/Suffix (6)**
  - *Two Sum*, *Contains Duplicate*, *Valid Anagram*, *Product of Array Except Self*, *Maximum Subarray* (Kadane's), *Majority Element* (Boyer-Moore Voting)
- **Strings, Two Pointers & Sliding Window (12)**
  - *Valid Palindrome*, *Longest Common Prefix*, *Longest Substring Without Repeating Characters*, *Merge Sorted Array*, *Remove Duplicates from Sorted Array*, *Remove Duplicates from Sorted Array II*, *Rotate Array*, *Remove Element*, *Move Zeroes*, *Container With Most Water*, *3Sum*, *Trapping Rain Water*
- **Stack (1)**
  - *Valid Parentheses*
- **Intervals & Greedy (14)**
  - *Best Time to Buy and Sell Stock*, *Merge Intervals*, *Insert Interval*, *Non-overlapping Intervals*, *Minimum Number of Arrows to Burst Balloons*, *Partition Labels*, *Jump Game*, *Jump Game II*, *Gas Station*, *Candy*, *Hand of Straights*, *Merge Triplets to Form Target Triplet*, *Valid Parenthesis String*, *Boats to Save People*
- **Binary Search (10)**
  - *Binary Search*, *Search Insert Position*, *Find First and Last Position of Element in Sorted Array*, *Search in Rotated Sorted Array*, *Search in Rotated Sorted Array II*, *Find Minimum in Rotated Sorted Array*, *Find Peak Element*, *Single Element in a Sorted Array*, *Median of Two Sorted Arrays* *(needs review)*, *Search a 2D Matrix*

---

## Constraint Analysis Quick Reference

From [`DSA_NOTES.md`](./DSA_NOTES.md) — a quick heuristic for choosing an algorithm based on input size N:

| Input Size (N) | Generally Safe | Usually Too Slow |
| --- | --- | --- |
| N ≤ 10 | Anything (even `O(n³)`) | — |
| N ≤ 100 | `O(n²)`, sometimes `O(n³)` | — |
| N ≤ 1,000 | `O(n²)` | `O(n³)` |
| N ≤ 100,000 | `O(n)`, `O(n log n)` | `O(n²)` |
| N ≤ 1,000,000 | `O(n)`, sometimes `O(n log n)` | `O(n²)` |

---

## AI Engineering Progress

Summarized from [`AI_ENGINEER_TRACKER.md`](./AI_ENGINEER_TRACKER.md):

| # | Topic | Status | Score | Key Concepts |
| --- | --- | --- | --- | --- |
| 1 | **Transformer** | Completed (Basic) | 7.5 / 10 | Attention, Self-Attention, Q/K/V, Tokens, Context Window, Transformer vs RNN/LSTM |
| 2 | **Embeddings** | Completed | 8.2 / 10 | Vector Representation, Similarity Search, Cosine Similarity, Embedding Model vs LLM |
| 3 | **Vector Database** | Completed | 8.8 / 10 | Chunks, Metadata, Pinecone, ChromaDB, FAISS, SQL vs Vector Database |
| 4 | **RAG** | Completed | 8.8 / 10 | Chunking & Overlap, Hybrid Search, Rerankers, Metadata Filtering, Top-K, Naive vs Advanced RAG, Fine-Tuning vs RAG |

---

## Study & Logging Workflow

1. **Practice** — Draft and test solutions locally in `python.py` (gitignored).
2. **Track** — Add the problem name and primary pattern to [`DSA Pattern Tracker.txt`](./DSA%20Pattern%20Tracker.txt) (flag anything that needs a revisit).
3. **Document** — Write up the core idea and complexities in [`DSA_NOTES.md`](./DSA_NOTES.md) using the format below.
4. **Archive** — Save the finalized snippet in [`dsa_code_archive.py`](./dsa_code_archive.py) under a `# LeetCode <id> - <Title>` comment.
5. **Expand** — Record new AI Engineering topics, scores, concepts, and resources in [`AI_ENGINEER_TRACKER.md`](./AI_ENGINEER_TRACKER.md).

### Note Entry Template

```markdown
Problem: <LeetCode # and Title>
Pattern: <Primary Pattern>
Idea:
1. <Key step or invariant>
2. <Pointer / data-structure update>
3. <Return condition>
Time Complexity: O(...)
Space Complexity: O(...)
```

---

## Notes

- [`dsa_code_archive.py`](./dsa_code_archive.py) is a **reference archive**, not a standalone runnable script — most entries are extracted LeetCode method bodies (with top-level `return` statements) kept for quick revision.
- Focus item to revisit: **Median of Two Sorted Arrays** (binary search on partitions).
