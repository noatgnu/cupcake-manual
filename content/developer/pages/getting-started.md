Title: About this manual
Order: 01
Summary: What the developer manual covers and the conventions it follows.

This manual covers architecture, releases and testing across the Cupcake repositories.
For repository-specific instructions, see the repository README, the npm package README
or the client test configuration in `cupcake/provision/client-tests/conftest.py`.

The commands and code on these pages come from runs that passed. Each one names the file, test or workflow it comes
from. Host names, addresses and passwords are replaced:

| In the examples | Stands for |
|---|---|
| `cupcake-k3s-1.your-tailnet.ts.net` | the k3s node running cupcake-master |
| `cupcake-1.your-tailnet.ts.net` | an appliance |
| `100.x.y.z` | a Tailscale address |
| `<password from cupcake-credentials.txt>` | a password read from a credentials file |
| `<your email>` | the email of your cupcake-master account |
