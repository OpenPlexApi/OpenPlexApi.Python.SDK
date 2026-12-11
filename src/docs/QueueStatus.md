# QueueStatus

The state of this queue   - deciding: At least one item is still being decided   - waiting: At least one item is waiting for transcode and none are currently transcoding   - processing: At least one item is being transcoded   - done: All items are available (or potentially expired)   - error: At least one item has encountered an error

## Enum

* `DECIDING` (value: `'deciding'`)

* `WAITING` (value: `'waiting'`)

* `PROCESSING` (value: `'processing'`)

* `DONE` (value: `'done'`)

* `ERROR` (value: `'error'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


