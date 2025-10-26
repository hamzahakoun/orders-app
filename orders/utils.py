from fastapi import Request

def extract_token_from_header(req: Request) -> str | None : 
    headers = req.headers
    auth_signature = headers.get('Authorization')

    if not auth_signature : 
        return None 
    
    parts = auth_signature.split("Bearer ")

    if len(parts) == 1 :
        return None 
    
    return parts[1]

