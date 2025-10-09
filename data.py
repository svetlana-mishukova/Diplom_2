class ResponseCode:
    responce_code_user_exists = {
"success": False,
"message": "User already exists"
}
  
    responce_code_field_missing = {
"success": False,
"message": "Email, password and name are required fields"
}
    responce_code_fielf_missing_login = {
"success": False,
"message": "email or password are incorrect"
}

    responce_code_successful_auth = {
"success": True,
"user": {
"email": "",
"name": ""
},
"accessToken": "Bearer ...",
"refreshToken": ""
}

    responce_code_logout = {
"success": True,
"message": "Successful logout"
}

    responce_code_creating_order_example = {
"name": "Краторный метеоритный бургер",
"order": {
"number": 6257
},
"success": True
}
    
    responce_code_lack_ingredients = {
"success": False,
"message": "Ingredient ids must be provided"
}
