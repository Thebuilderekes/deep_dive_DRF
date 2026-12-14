Django rest framework is used to build REST APIs


## Rest APIs
REST APIs are useful for when you have multiple platforms accessing data like
mobile and web and you want to make it possible for response to contain
data(usually in JSON) to be shared and rendered on the client without limiting
that data to HTML only rendered as is the case of with building with Django and
having the HTML rendered in the server and served to the browser using its
template system.


### Core principles of REST API
- Client-server architecture
- Statelessness - all the data needed by the server is contained in the request
  so the server does not store any data.
- Cacheability
- Layered system
- Code on demand - server can send back executable code to client to extend
  functionality, this is optional and often avoided in practice
- Uniform interface - resource identification - endpoints for each resource,
  standard HTTP methods, self descriptive messages
  - Self descriptive messages
- HATEOAS - Hypermedia as the engine of  application state: responses can include
  links to guide users to next actions


## Why django rest framework?
- Even though for serving server rendered HTML pages, it requires manual
handling of authentication and authorization logic, request-response code
that can lead to repetitions and unnecessarily long code structures making it
hard to scale but with Django RF you get a more structured way of handing these
things and it allows you to avoid that repetition because of the structure that
Django rest framework provides.
-

## serializers
This file is where data is checked and validated before it is converted into
the format that is necessary for data to be sent from django to database and
back to client.

- Serialization converts complex data—such as Django model instances, querysets,
or Python dictionaries—into primitive Python data types that DRF's renderers
can turn into JSON for an API response to the client.

- Deserialization takes incoming request data (such as JSON from a POST, PUT, or
PATCH body), parses it into native Python types, runs validation rules, and
converts it into validated data or saved Django model instances for data to be
saved in a database.


## The common types of serializers
- Serializer --- *use when you need deep control of what the serializer does*
- ModelSerializer --- *use this over serializer because its simpler*
- HyperLinkedModelSerializer


## Response class
In Django REST Framework (DRF), `rest_framework.response.Response` is a response wrapper that takes unrendered Python data (such as dictionaries, lists, or serializer.data) and defers final wire rendering until DRF finishes content negotiation.
Unlike standard Django HttpResponse, which expects already-rendered strings or bytes, Response adapts its output format—such as JSON or DRF's browsable HTML API—to match the client's request and the view's renderer configuration.


- The `DEFAULT_RENDERER_CLASSES` settings in the `settings.py` file determines
which renderer to choose based on the clients request accept headers.
JSONRenderer is the default renderer in the settings



### HTTP action verbs
- GET
Get is used to fetch a resource from a server
GET does not contain a body.
- POST
POST request used to send data to a server for storage or processing contains
body, used to update or replace data. Contains all data to be sent to the server
in the body of the request.
- PUT
PUT request is used to update or replace an existing resource on a
server with all the resources contained in the body of the request
- PATCH
PATCH request used for partial update of data without sending the complete resource
to the server
- DELETE - used to delete existing data in the server. Does not contain a body

HTTP request
- URL
- headers
- Body

oldword

HTTP response
- status
- headers
- body
- cookies - optional
- other meta data

## Data flow in requset-response cycle using Django and django DRF

CLIENT (React / Browser / Mobile App)
            │
            │ HTTP Request (JSON)
            ▼
URL Router (urls.py)
            │
            ▼
DRF View / ViewSet
            │
            ▼
DRF Parser
(JSON → Python data)
            │
            ▼
request.data
            │
            ▼
DRF Serializer
(validation + conversion from json to python object)
            │
            ▼
validated_data
            │
            ▼
Django Model
            │
            ▼
Django ORM finds models and generates SQL query
            │
            ▼
SQL Query
            │
            ▼
PostgreSQL Database
            │
            │ (Data Returned)
            ▼
SQL Result
            │
            ▼
django ORM creates Model Instance(s)
            │
            ▼
Django rest framework
            │
            ▼
Serializer
(coverts Model data → Python dictionary)
            │
            ▼
serializer.data containing python dictionary
            │
            ▼
Response
            │
            ▼
Django rest framework Renderer
(coverts Python dictionary → JSON)
            │
            ▼
HTTP Response in JSON format
            │
            ▼
CLIENT

# 1. URL Router (urls.py) maps the URL -> ViewSet
# 2. ViewSet method executes:
def create(self, request, *args, **kwargs):
    # 3. Parser triggers when reading request.data (JSON string -> Python dict)
    ``raw_data = request.data``
    # 4. Serializer initialized with raw Python data
    serializer = self.get_serializer(data=raw_data)

    # 5. Serializer validates data -> generates serializer.validated_data
    serializer.is_valid(raise_exception=True)

    # 6. serializer.save() triggers Model creation via ORM -> SQL -> PostgreSQL
    # 7. PostgreSQL returns row -> ORM creates Model Instance
    instance = serializer.save()

    # 8. Serializer serializes Model Instance -> serializer.data (Python dict)
    # 9. Response object passed to DRF Renderer (Python dict -> JSON string)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


## Errors and solutions
- Error message from Pyright about validate is gold! It pinpoints the exact
  reason for the type-checking conflict: Django REST Framework's base Serializer
  class defines the second parameter of validate method as attrs, not data.




## Testing of API
- This can be done using postman or django's own built in
client and tests can be written to test each serializer view.
- Using postman, to test locally point to the
  `localhost:8000/api/serializer-app-folder-name/serializer-name/` and call with
  whatever HTTP method you have created

## Making requests to API
- Making a POST requests requires that you have a body that contains the JSON
details of the data that you want sent to the database through the API.
- POST requests should not contain query parameters as this is unsafe and can be
  logged by proxies. Bodies are not processed by proxies so this makes it safe.
- GET requests can contain query parameters.


## codes and their meaning
200 - OK
201 - resource created
204 - no content (when you send a delete request)






## Things to note
- Django automatically adds primary key column to the table when a model is created and migrated.
- Individual verb requests will have to be created for every action that would
be taken to work with django RF. SO you can expect to have PUT, POST, GET,
DELETE, created and used across all possible requests

## serializers
This file is where data is checked and validated before it is converted into
the format that is necessary for data to be sent from django to database and
back to client.

### using serializer to create a python dictionary of data

Putting an instance of a model into the serializer like so `ToySerializer(toy1)` is saying that you
want to create a python dictionary that has those details e.g
``````
serializer_for_toy1 = ToySerializer(toy1)
print(serializer_for_toy1.data)

//prints the python dictionary
{
    'id': 3,
    'created': '2026-10-06T20:51:29.363058Z',
    'name': 'Toy Car',
    'description':
    'A small red toy car',
    'toy_category':'Vehicle',
    'release_date':'2026-10-06T12:00:00Z',
    'was_included_in_home':True
}

``````


## Nested serializers
You can have one serializer wanted to access the data in another
serializer. When this happens as seen when the `platform` column in the
`watchListSerializer` refer to the data from the `streamPlatformSerializer`
This approach is called nested serializer. This is happening because platform in
`watchlist` model had already pointed to the `streamPlatform` model as a foreign key so the serializer continues that behavior


## using depth to show nested relationships
What it does: An integer that controls how many levels deep related foreign key models should be automatically nested into rich JSON objects instead of raw ID integers.
As seen in the relationship between `WatchList` and `StreamPlatform` indicated by the platform field in the `WatchList`

``
class Meta:
  depth = 1
``
this will have the following effect on JSON for platform:

``
{
    "id": 1,
    "title": "Stranger Things",
    "storyline": "Kids in a small town face supernatural forces...",
    "active": true,
    "platform": {
        "id": 2,
        "name": "Netflix",
        "about": "A streaming entertainment service",
        "website": "https://www.netflix.com"
    }
}
``
(Now, the foreign key automatically transforms into a nested JSON object with all of the platform's field-value pairs!)
⚠️ A Senior Developer Note on depth:

### NOTE
While depth is a fantastic, quick shortcut for reading/retrieving data (GET requests), it comes with a major limitation: it makes fields read-only.

If you use depth = 1, clients will no longer be able to create or update a watchlist item by sending {"platform": 2} in a POST or PUT request; DRF will expect a nested dictionary for the platform instead.

Because of this, senior deVelopers usually avoid depth for production APIs where users need to write or update data, and instead use explicit nested serializers or fields like SlugRelatedField / PrimaryKeyRelatedField that you used earlier.

## Using custom serializers
Moving custom relational field logic into a separate **`fields.py` file** is a hallmark of clean, senior-level Django architecture. It keeps your `serializers.py` clean and ensures that complex, reusable field-parsing logic isn't duplicated across multiple models.

You need a **custom relational field** (or a custom serializer field) when DRF's built-in options (`PrimaryKeyRelatedField`, `SlugRelatedField`, `StringRelatedField`) are too rigid for your business logic.


### 1. Read/Write Asymmetry (The Most Common Scenario)

* **The Problem:** When a user sends a request (**POST/PUT**), they only want to send a simple ID (e.g., `"platform": 2`). But when they view the data (**GET**), you want the API to return a fully nested, rich dictionary of that platform instead of just an integer.
* **Why Built-ins Fall Short:** Standard fields handle *either* IDs for both read/write or full objects for both read/write, but handling them differently requires custom overrides.
* **The Custom Solution:** A custom field in `fields.py` overrides **`to_representation()`** to output a full object on read, and **`to_internal_value()`** to parse an incoming ID on write.

### 2. Complex Custom Formatting or Concatenation

* **The Problem:** You want a related field to display a custom formatted string that combines multiple database columns. For example, instead of just returning a user's username or ID, you want a review's user field to display: `"Jane Doe (Verified Buyer - ID: 45)"`.
* **Why Built-ins Fall Short:** `SlugRelatedField` only points to a single database column, and `StringRelatedField` relies entirely on the model's `__str__` method, which might not be what your API consumers need.
* **The Custom Solution:** A custom field inherits from `serializers.RelatedField` and constructs a custom string representation dynamically.

### 3. Context-Aware or Dynamic Querysets

* **The Problem:** The allowed choices for a foreign key relationship need to change dynamically based on **who is making the request** (e.g., regular users can only assign items to public platforms, but admin users can assign them to private platforms).
* **Why Built-ins Fall Short:** Standard `queryset=` definitions are static and evaluated once when the application boots up.
* **The Custom Solution:** A custom field can inspect `self.context['request']` dynamically during validation to filter the queryset on the fly.

### 4. Code Reusability Across Multiple Models (`fields.py`)

* **Why `fields.py`?** If you have custom relationship-handling logic (like a custom encrypted ID decoder or a custom URL resolver) that is shared across your `Watchlist`, `Review`, and `StreamPlatform` serializers, writing it inline violates DRY.
* By isolating it in a `fields.py` file, you create modular, plug-and-play field components that you can import anywhere:
```python
# serializers.py
from .fields import CustomEncryptedForeignKeyField

class WatchlistSerializer(serializers.ModelSerializer):
    platform = CustomEncryptedForeignKeyField(queryset=StreamPlatform.objects.all())

```


### What a Custom Field Looks Like Under the Hood

To give you an idea of what lives inside a custom field class in `fields.py`, it typically looks like this:

```python
from rest_framework import serializers

class CustomPlatformField(serializers.RelatedField):
    """
    Custom field that accepts an ID on write (POST/PUT)
    but renders a full dictionary on read (GET).
    """
    def queryset(self):
        # Dynamically define allowed records
        return StreamPlatform.objects.all()

    def to_representation(self, value):
        # What the client sees on a GET request
        return {
            "id": value.id,
            "name": value.name.upper() # Custom transformation example
        }

    def to_internal_value(self, data):
        # What the backend processes on a POST/PUT request (expects an ID)
        try:
            return StreamPlatform.objects.get(pk=data)
        except StreamPlatform.DoesNotExist:
            raise serializers.ValidationError("Platform ID does not exist.")

```


## The difference between serializers.Serializer and serializers.ModelSerializer

The difference between serializers.Serializer and serializers.ModelSerializer in Django REST Framework comes down to manual writing versus automatic scaffolding.

Here is how they differ and when you should use each.
1. serializers.Serializer (The Manual Way)

A standard Serializer is essentially a blank canvas. It behaves very much like a Django forms.Form.

### How it works:

You must explicitly declare every single field, its data type, and its validation rules line by line. It has no built-in connection to a database model.

Creating/Updating Objects: Because it doesn't know how your database models are structured, you have to manually write the .create() and .update() methods inside the serializer to tell it how to save the data.

    Code Example:
    Python

    class WatchlistSerializer(serializers.Serializer):
        title = serializers.CharField(max_length=30)
        storyline = serializers.CharField(max_length=200)
        active = serializers.BooleanField()

        def create(self, validated_data):
            # You must write this logic yourself
            return WatchList.objects.create(**validated_data)

2. serializers.ModelSerializer (The Automated Way)

A ModelSerializer is a shortcut designed specifically for Django database models. It behaves like a Django forms.ModelForm.

ModelSerializer comes implicitly with the create method so you dont have to
explicitly create one.

### How it works:

By linking it to a model via a Meta class, DRF automatically inspects your model fields (their types, nullability, max lengths, and foreign keys) and generates the corresponding serializer fields for you.

Creating/Updating Objects: It comes with built-in .create() and .update() methods out of the box. You don't have to write any boilerplate code to save data to the database.

    Code Example:
    Python

    class WatchlistSerializer(serializers.ModelSerializer):
        class Meta:
            model = WatchList
            fields = ['id', 'title', 'storyline', 'active']
            # DRF automatically creates CharField and BooleanField based on the model!


## Validation in serializers
### When Do You Need Manual Validation?
You only need to write manual validation for custom business logic that your database or basic field types cannot possibly know about. For example:
- Restricting a number range (e.g., ensuring a rating is strictly between 1 and 5).
- Cross-field validation (e.g., ensuring a certain category requires a description, or checking that an end date is after a start date).
- Custom security rules (e.g., blocking specific banned keywords or words like "spam" in a review).

**Summary**
- Standard Rules (Types, Required Fields, Uniqueness, Foreign Keys): Handled 100% automatically by ModelSerializer.
- Business Logic & Custom Rules: Written manually using validate_<fieldname> or object-level validate(self, attrs).


## Relation fields
- PrimaryKeyRelatedField
- StringRelatedField
- HyperLinkRelatedField
- HyperLinkedIdentityField
-



## URL routing and viewsets
DRF integrates with django's urls.py to map routes to corresponding viewsets



## JSONRenderer — Understand it, but don't focus heavily on it
`from rest_framework.renderers import JSONRenderer`
JSONRenderer converts DRF's Python representation into JSON.

Conceptually:

Django model
     ↓
Serializer
     ↓
Python representation
     ↓
JSONRenderer
     ↓
JSON

For example, your:

``serializer = ToySerializer(toy1)``

``serializer.data``

gives you the serialized representation.
DRF can then render that representation as JSON when returning an API response.
In normal DRF development, you usually don't manually call JSONRenderer.
You might see it in tutorials demonstrating how serialization works:
serializer = ToySerializer(toy)
json_data = JSONRenderer().render(serializer.data)


This one:

```python
from rest_framework.renderers import JSONRenderer
```

is **still valid in modern Django REST Framework**, but you generally **don't need to use it directly** in everyday DRF development.

### What `JSONRenderer` does

It converts Python data into JSON.

For example:

```python
from rest_framework.renderers import JSONRenderer

data = {
    "name": "Toy Car",
    "price": 5000
}

json_data = JSONRenderer().render(data)

print(json_data)
```

Conceptually:

```text
Python data
    ↓
JSONRenderer
    ↓
JSON
```

The output is essentially:

```json
{"name":"Toy Car","price":5000}
```

### Why you probably don't need it

When you're building a normal DRF API, DRF handles rendering for you.

For example:

```python
from rest_framework.response import Response
from rest_framework.views import APIView

class ToyView(APIView):
    def get(self, request):
        return Response({
            "name": "Toy Car",
            "price": 5000
        })
```

You don't need:

```python
JSONRenderer().render(...)
```

**DRF's response/rendering system handles the conversion**

```text
ToyView
   ↓
Response(...)
   ↓
DRF renderer
   ↓
JSON response
   ↓
Browser / React / client
```

### What you should know
I'd recommend **understanding what `JSONRenderer` is**, because it helps you understand the architecture:

**Serializer prepares the data; renderer determines how that data is represented in the HTTP response.**


## Viewsets and routers
### 1. What ViewSets are Intended For

In Django REST Framework (DRF), **ViewSets** are designed to solve the **"Two-Class Problem"** and eliminate code duplication.

Instead of writing separate classes for listing/creating resources (`ListCreateAPIView`) and retrieving/updating/deleting individual resources (`RetrieveUpdateDestroyAPIView`), a ViewSet bundles **all standard CRUD operations (List, Create, Retrieve, Update, Destroy) into a single Python class**.

Their core intent is to let developers focus on defining *what* data model and serializer a view handles, while DRF automatically handles the mapping of different HTTP methods (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) to corresponding actions within that single class.


### 2. Tradeoffs of Using ViewSets


ViewSets and **Routers** (`DefaultRouter`, `SimpleRouter`) are practically married; while you *can* technically wire a ViewSet manually in `urls.py`, routers are what unlock their true power.

* **ViewSets Provide the Logic:** The ViewSet defines *what* actions exist (e.g., list, create, retrieve), but it doesn't know its own URL path.
* **Routers Provide the Mapping:** The router inspects the ViewSet and **automatically generates all standard URL patterns** behind the scenes.

For example, registering a `ProductViewSet` with a `DefaultRouter`:

```python
router = DefaultRouter()
router.register(r'products', ProductViewSet)

```

Automatically tells Django to map:

* `GET /products/`  `list` action
* `POST /products/`  `create` action
* `GET /products/1/`  `retrieve` action
* `PUT /products/1/`  `update` action
* `DELETE /products/1/`  `destroy` action

Without routers, you would have to manually write individual `path()` entries linking specific HTTP methods to ViewSet actions using `.as_view({'get': 'list', 'post': 'create'})`. Routers eliminate that boilerplate entirely.


## Types of viewsets
- ModelViewset
- GenericViewset
- ReadOnlyModelViewset
- ViewSet


## Router
This is essentially how the routes for the urls are created. There are two
types:
- SimpleRouter
- DefaultRouter

### anatomy of the router
- A prefix
- A viewset
- A basename (optional depending on the availability if a query set attribute
  in the viewset)

## Validators
- FInd out why they are important and the situations where there are not
  necesary because they have been implemented in the models. And How to setup up
  validators so they are reuseable


## Authentication
### ⚡ Need-to-Know: DRF Authentication & Exception Handling

A quick reference guide to how Django REST Framework processes identity and handles security failures under the hood.


### 1. The Core Authentication Flow

DRF decouples **authentication** (who you are) from **authorization** (what you can do).

* **The Request Wrap:** When a request hits an `APIView`, DRF wraps Django’s standard request into its own `Request` object.
* **The Authentication Waterfall:** DRF loops through your configured `DEFAULT_AUTHENTICATION_CLASSES` sequentially.
* If an authenticator finds its credential (e.g., an HttpOnly cookie or Bearer header), it validates it and returns a `(user, auth)` tuple bound to `request.user`.
* If it fails to find its credential, it returns `None` and gracefully falls through to the next class in the stack.


* **The Permission Gate:** Only *after* authentication finishes does DRF check permissions (e.g., `IsAuthenticated`), raising a `403 Forbidden` if `request.user.is_authenticated` is false.


### 2. How DRF Handles Auth Failures Out of the Box

When an authentication class encounters a *corrupted, forged, or expired* credential (rather than just missing one), it immediately halts the waterfall by raising an exception—typically `rest_exceptions.AuthenticationFailed` or `InvalidToken`.

1. **Exception Propagation:** The exception bubbles up out of the authentication pipeline before the view logic ever executes.
2. **DRF Exception Handler:** DRF intercepts this exception via its built-in `exception_handler` utility.
3. **The HTTP Response:** It translates the exception into a standardized JSON error response with an HTTP status code of `401 Unauthorized` (for authentication failures) or `403 Forbidden` (for permission failures).


### 3. Customizing Auth Failures & Exception Handling

If you need to change how authentication errors are structured, logged, or formatted for your frontend client, you have three primary customization hooks:

#### A. Customizing the Global Exception Handler

You can override DRF's default exception handler to intercept authentication errors and reshape the JSON payload (e.g., adding custom error codes or formatting fields for a React frontend).

```python
# utils/exceptions.py
from rest_framework.views import exception_handler

def custom_exception_handler(exc, context):
    # Call DRF's default handler first to get the standard response
    response = exception_handler(exc, context)

    if response is not None:
        # Customize the structure for 401 Unauthorized errors
        if response.status_code == 401:
            response.data = {
                "error": "Authentication Failed",
                "detail": response.data.get("detail", "Invalid or expired credentials."),
                "code": "token_invalid"
            }

    return response

```

*Configured in `settings.py`:*

```python
REST_FRAMEWORK = {
    'EXCEPTION_HANDLER': 'myproject.utils.exceptions.custom_exception_handler'
}

```

#### B. Customizing Custom Authentication Classes

If you write a custom authenticator (like your `CookieJWTAuthentication`), you control the exact moment an exception is thrown. Instead of letting generic errors bubble up, you can explicitly raise DRF exceptions with tailored messages:

```python
from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed

class CookieJWTAuthentication(BaseAuthentication):
    def authenticate(self, request):
        token = request.COOKIES.get('access_token')
        if not token:
            return None # Fall through to next class if missing

        try:
            # Validate token logic...
            pass
        except Exception:
            # Custom message returned to the client
            raise AuthenticationFailed('Your secure session cookie is invalid or has expired.')

```

#### C. Handling Silent Fallbacks vs. Hard Failures

A crucial architectural decision when building hybrid auth stacks (like cookies + headers) is knowing when to return `None` versus raising an exception:

* **Return `None**` if the token is simply *absent* (allowing fallback authenticators a chance to run).
* **Raise `AuthenticationFailed**` if a token is *present* but invalid or expired (halting the chain immediately so an attacker can't bypass checks by falling back to a weaker method).


## Permissions
Permission checks are always run at the very start of the view, before any other code is allowed to proceed. Permission checks will typically use the authentication information in the request.user and request.auth properties to determine if the incoming request should be permitted.

## Permissions are checked on 2 levels
- View level permissions are first evaluated
- then, object level permissions
- if these fail then 403 forbidden status code is sent to the client


- If no permission_classes are specified then Default permissions are set to
  `AllowAny` meaning anyone can access or view the API




- look at the official django rest framework website and check got the
  `rest_framework.permissions`

## Built-In Classes for permissions
Although you can create your own permission classes, DRF comes with seven built-in classes intended to make your life easier:

- AllowAny
- IsAuthenticated
- IsAuthenticatedOrReadOnly
- IsAdminUser
- DjangoModelPermissions
- DjangoModelPermissionsOrAnonReadOnly


## custom permissions
- example of custom permissions is premium user access
- implementing rate limiting or throttle based on user roles
-



## Throttling
DRF explicitly warns developers not to rely on its built-in throttling as a standalone security mechanism against Denial-of-Service (DoS) attacks.
However, DRF throttling was released—and remains widely used—because application-level rate limiting solves business logic problems that infrastructure-level tools cannot easily see.

 ### Why DRF Throttling Exists
• User and Tier-Based Quotas: Infrastructure firewalls (like Nginx, AWS WAF, or Cloudflare) generally only see IP addresses and raw HTTP headers.
They do not easily know if a request comes from a "Free Tier" user or an "Enterprise" user in your database.
DRF throttling sits inside your application context, allowing you to easily limit UserA to 100 requests/day and UserB to 10,000 requests/day.
• Protecting Expensive Endpoints: Not all API calls cost the same. A request to /api/health/ is cheap, while /api/generate-pdf-report/ might spike your CPU. DRF's ScopedRateThrottle lets you lock down specific views without writing complex web-server rules.
• Preventing Accidental Abuse and Scraping: Most API traffic spikes aren't malicious botnets; they are legitimate users writing a bad while loop or scraping data too aggressively. DRF throttling cleanly returns a standard 429 Too Many Requests response with a Retry-After header, telling well-behaved clients to slow down before they crash your database.
• Batteries-Included Convenience: For small-to-medium apps, internal tools, or early-stage MVPs, setting up distributed edge rate-limiting is overkill. DRF gives you functional rate limiting out of the box using your existing cache backend (like Redis) with five lines of configuration.

### Why DRF Tells You Not to Rely on It

The warning in the DRF docs is about where the request gets stopped in the lifecycle:
1. The Request Already Hit Python: For DRF to throttle a request, the traffic has already passed through your load balancer, hit your WSGI/ASGI server (Gunicorn/Uvicorn), booted up Django's middleware stack, and possibly queried your database to authenticate the user.
2. Resource Exhaustion: If an attacker sends 50,000 requests per second, DRF will dutifully reject 49,990 of them with a 429 error. However, the sheer CPU and memory cost of parsing those 50,000 requests in Python will still crash your server.
3. Cache Race Conditions: DRF's default throttling relies on standard cache get and set operations rather than atomic operations (like Redis Lua scripts). Under massive concurrent load, multiple requests can slip past the limit simultaneously before the cache counter updates.

Summary: Layered Defense

Think of rate limiting as a two-layer system rather than an either/or choice:

Layer	Tool Examples	Primary Job
Edge / Infrastructure	Cloudflare, AWS WAF, Nginx	Security & Stability: Drop malicious floods, DDoS attacks, and bad IPs before they ever touch Python.
Application	DRF Throttling	Business Logic & Fair Use: Enforce subscription tiers, protect heavy database queries, and manage polite API consumers.

DRF throttling isn't a broken security tool; it is a usage-management tool that happens to look like a security tool.
Are you trying to protect your API from a specific issue, or deciding how to structure rate limits for your app? If you share:
• Your hosting/infrastructure setup (e.g., Nginx, Cloudflare, AWS)
• Whether you need user-tier limits or DDoS protection


## Pagination
## Filtering, ordering and searching

## Versioning
Versioning an API in DRF is a way that you can serve different versions of an API
for example through the serialization process depending on the version that is provided

### Global Configuration
You can define the default versioning scheme globally in your settings.py file:

```python
REST_FRAMEWORK = {
    'DEFAULT_VERSIONING_CLASS': 'rest_framework.versioning.Namespace Versioning',     'DEFAULT_VERSION': 'v1',     'ALLOWED_VERSIONS': ['v1', 'v2'],     'VERSION_PARAM': 'version',
    }
    ```

## Types of versioning
- UrlpathVersioning
- QueryparameterVersioning
- HeaderVersioning
- NamespaceVersioning
- AcceptHeaderVersioning

## components of an API definition
- servers array


oldword
