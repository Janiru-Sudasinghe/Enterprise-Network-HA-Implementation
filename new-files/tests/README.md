# Test record
## Performed
IPv6 failover: passed, as reported by the author. The exact steps, date and device output were not recorded.

## Procedure for a future retest
These steps have not been recorded as run. Save the real output of each.

1. `show standby brief` on both switches.
2. Start a continuous ping from a client.
3. Shut down the primary path and note any lost replies.
4. Run `show standby brief` and `show ipv6 route` again.
5. Restore the path and confirm recovery.
