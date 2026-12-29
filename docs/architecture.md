# Architecture

Sources produce a normalized Server. The CLI selects adapters and core delegates
to the configuration manager. Adapters resolve paths and transform server
entries into native formats. The manager parses documents and writes atomically.
