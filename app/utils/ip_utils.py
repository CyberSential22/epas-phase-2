def get_client_ip(request):
    """
    Get the real IP address of the client, respecting proxy headers
    when deployed behind a reverse proxy like Vercel or Render.
    """
    # X-Forwarded-For can contain a list of IPs; the client's IP is the first one
    x_forwarded_for = request.headers.get('X-Forwarded-For')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0].strip()
        
    # Some proxies use X-Real-IP
    x_real_ip = request.headers.get('X-Real-IP')
    if x_real_ip:
        return x_real_ip
        
    # Fallback to remote_addr (useful for local development)
    return request.remote_addr
