# generate JWT token 
curl --location 'localhost/auth/register' \
--header 'Content-Type: application/json' \
--data '{
    "username":"<string>"
}'

# register an order 
curl --location 'http://localhost/orders/order' \
--header 'Content-Type: application/json' \
--header 'Authorization: Bearer <JWT_TOKEN>' \
--data '
        {
            "identifier":"<string>",
            "amount":<int>
        } 
'

# get all orders in db
curl --location 'http://localhost/db/lget/orders'

# get all users in db
curl --location 'http://localhost/db/lget/users'