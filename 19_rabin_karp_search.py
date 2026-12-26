def rabin_karp_search(pattern, text, base= 10): 

    m = len(pattern) 
    n = len(text) 
    p_hash = 0 # Hash value for pattern
    w_hash = 0 # Hash value for first window of text
 
    results = [] 
    for i in range(m): 
        p_hash = p_hash + ord(pattern[i])*pow(base, i) # pattern hash 
        w_hash = w_hash + ord(text[i])*pow(base, i) # 1st window hash
    # Slide the pattern over text one by one
    for i in range(n - m + 1): 
        # Check if hash values match
        if p_hash == w_hash: 
            # If hashes match, verify actual characters
            if text[i:i + m] == pattern: 
                results.append(i) 
        # Calculate hash value for the next window: 
        # Remove leading digit, add trailing digit, efficient hash calculation
        if i < n - m: 
            w_hash =(w_hash - ord(text[i]))/base+ord(text[i+m])*pow(base, m-1) 
    
    return results 
#######################################################
# Example usage
text = "Dept of CSE Dept CSE Dept Hello Dep"
pattern = "Dept"
positions = rabin_karp_search(pattern, text) 
print(f"Pattern found at indices: {positions}")
