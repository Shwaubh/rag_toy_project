# rag_toy_project

RAG 
Understand it and Build with it
Foundations -> Fundamentals -> Hands-on Engineering -> Advanced -> Evaluation -> Production -> Architect

---

What is RAG ?
Why RAG ?
Keyword Search RAG

---
Why not paste everything in Context ?

Accuracy :  
            Models often miss details buried in the middle of a huge prompt
            lost in the middle problem 
            More context can mean worse answers.
Speed :
            More input tokens means slower responses.


---

Embeddings
    how computers understand meaning
        - its GPS coordinates for your text
    ---
        * when is your team available? -> vectors
        * support hours for your guys? 

                vs
        when is your team available so I can ask them about 
        refund, purchase, request them less than 30 day refund policy


---

# Top-K
    * top-k retrieval
        retrieve k docs
    * risks with top-k
        Noise
        Distraction and Mixing
    * impact on recall and precision
        Recall    = (useful items retrieved) / (all useful items that exist)
        Precision = (useful items retrieved) / (all items retrieved)
        
Where top-K comes in

K is the size of your bag. You choose how many documents to grab. Take your two-intent query, where Refund and Shipping are both truly relevant (2 relevant docs out of 3):

K	Retrieved	                     Precision	      Recall
1	Refund	                               1/1 = 1.0	        1/2 = 0.5 (missed Shipping)
2	Refund, Shipping	               2/2 = 1.0	         2/2 = 1.0
3	all three	                                2/3 = 0.67	         2/2 = 1.0

    * where top-k fails


# Chunking


docs = [
    
    "Refund policy: Customers can request a full refund within 30 days of purchase.",
    
    "Shipping: Orders ship within 2 business days...",
    
    "Support hours: Our support team is available Monday to Friday...",
]

- Whole Doc = 
    "Refund policy: Customers can request a full refund within 30 days of purchase. Shipping: Orders ship within 2 business days... Support hours: Our support team is available Monday to Friday..."

- real world: a 50-page product manual.
    
- A process to split your documents into chunks and store 
those chunks as embedded vectors

- A vector represents one point in meaning-space.
- Think about a query : "what does the warranty cover?"
  - If we encode whole 50-page manual as one vector, it might contain warranty, installation,FAQs,etc
  - its basically an average of complete meaning of the 50-page manual
  - the query might not be a strong match
  - But if we store the 50-page manual in chunks and have chunked vectors, the above query will be a strong match to warranty section
  - one chunk = one idea
- The mental model

- Think of a library
  - If you had one shelf labeled "Everything", finding a book on warranties requires reading everything. 
  - If you organize the library into sections — Fiction, Science, Law, Warranties — you go straight to the right section. 
  - Chunking is how you create those sections from raw text.
- A chunk should contain exactly one complete thought that can be retrieved and used as a standalone answer.
- sweet spot in production is 256 to 512 tokens per chunk, with ~10-15% overlap between chunks.

# Fixed Size Chunking
