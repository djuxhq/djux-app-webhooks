# Djux App: Webhooks

Inbound and outbound webhook endpoint framework.

## Install

Add `webhooks` to `INSTALLED_APPS`, include `webhooks.urls`,
and run migrations.

```python
INSTALLED_APPS += ["webhooks"]
urlpatterns += [path("api/webhooks/", include("webhooks.urls"))]
```

## API

- `GET /api/webhooks/webhooks/` - list records
- `POST /api/webhooks/webhooks/` - create a record
- `GET /api/webhooks/webhooks/<slug>/` - retrieve a record
- `PUT/PATCH /api/webhooks/webhooks/<slug>/` - update a record
- `DELETE /api/webhooks/webhooks/<slug>/` - delete a record

The primary model is `WebhookEndpoint`. Records include `name`, `slug`,
`description`, `status`, and flexible JSON `metadata` fields.
