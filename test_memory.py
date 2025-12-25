from memory import store_memory, retrieve_memory

store_memory("user1", "Asked about order status for order 123", "conv1")

res = retrieve_memory("order status")
print(res)
