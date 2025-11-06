// @ts-nocheck

import { attach } from 'neovim'
import express from 'express'

const app = express()
const port = 3003

// Exposes a simple HTTP server that opens files in a running NVIM session
// 1. Expose nvim to specific socket: `nvim --listen /tmp/nvimsocket`
// 2. Request `localhost:3003/?file=path/to/file` to open `path/to/file` inside this NVIM session
app.get('/', async (req, res) => {
  const socket = req.query.project
    ? `/tmp/nvimsocket-${req.query.project}`
    : '/tmp/nvimsocket'

  const nvim = attach({ socket })
  res.set('Access-Control-Allow-Origin', '*')
  await nvim.command(`e ${req.query.file}`)
  nvim.transport.reader.end()
  res.send('Ok!')
})

app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
})
