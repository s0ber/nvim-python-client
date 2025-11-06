# Neovim HTTP Client

### Run client

```sh
docker compose up
```

### Run NVIM on specific port

```sh
nvim --listen 0.0.0.0:6660
```

### Run vim commands through HTTP

```ts
const cmd = encodeURIComponent('e my_file.ts')
const nvimPort = 6660

fetch(`http://localhost:3007/cmd?nvimPort=${nvimPort}&cmd=${cmd}`)
```
