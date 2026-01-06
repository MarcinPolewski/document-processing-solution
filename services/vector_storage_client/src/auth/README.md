# Purpose of this domain/module 
Provide all necessary components for authorization/authentication from withing microservice. 

# Components 
- AuthorizationContext 
    - responsible for storing context variable stored to given http request, which contains current AuthenticatedUser 
- JwtTokenMiddleware 
    - intercepts every request to microservice. If token is not present or is invalid will return 401 
    - if JWT token validation is successfull, it open an autorization context. Now, later in code, when we perform AuthorizationContext.get_authorized_user() we will get AuthenticatedUser object, that has been set withing this middleware as a result of decoding JWT token