# Code-review exercise from the lesson studio: this code is deliberately
# flawed and is not meant to run. Find the problems; do not copy it.

def process_all(batches):
    seen = []
    queue = []
    for batch in batches:
        for doc_id in batch:
            if doc_id not in seen:
                seen.append(doc_id)
                queue.append(doc_id)
    while queue:
        handle(queue.pop(0))
