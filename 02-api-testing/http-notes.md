# HTTP Basics — My Notes

| Method | What it does | My Example |
|---|---|---|
| GET | Read data | Get booking list |
| POST | Create new record | Create new booking |
| PUT | Replace fully | Replace whole booking |
| PATCH | Partial update | Update booking firstname |
| DELETE | Remove | Delete booking |

| Status range | Meaning |
|---|---|
| 2xx | Success |
| 3xx | Redirect |
| 4xx | Client error |
| 5xx | Server error |

First Postman test: `GET https://restful-booker.herokuapp.com/booking` → `200 OK`