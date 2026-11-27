Why question:    

What is the difference between returning {"error": ...} with a 200 and raising HTTPException(404)? Why does it matter to an API client?

Answer:   
Returning {"error": "Book not found"} normally sends HTTP 200 OK. The body describes an error, but the status tells the client the request succeeded.

Raising HTTPException(status_code=404, detail="Book not found") stops the endpoint’s execution and sends HTTP 404 Not Found, with the JSON body {"detail": "Book not found"}.

This matters because API clients use status codes to decide what happened:

With 200, JavaScript’s response.ok is true, and Python’s response.raise_for_status() does nothing. The client must inspect your custom "error" field to detect failure.
With 404, response.ok is false, and raise_for_status() raises an exception. The client can use standard error handling to show “not found.”
The key difference is the HTTP status code, not whether the JSON field is called "error" or "detail".



