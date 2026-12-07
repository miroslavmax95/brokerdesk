# BrokerDesk requirements (v2)

- A client needs a name and an email. The UI button is "Add client" (renamed in v2).
- The client list shows all clients. It may take up to 1 second to load.
- A loan application needs an existing client, a positive loan amount and property value.
- LVR (loan / property value) above 95% must be rejected. Exactly 95% is allowed.
- Stages move one step forward only: Lead, Submitted, Approved, Settled.

API: GET and POST /api/clients, GET and POST /api/applications, PATCH /api/applications/{id}
