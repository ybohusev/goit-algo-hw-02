from queue import Queue
import uuid

queue: Queue[dict[str, str]] = Queue()

def generate_request():
    req = {
        'id': str(uuid.uuid4()),
        'data': 'Sample request data'
    }
    queue.put(req)

def process_request():
    if not queue.empty():
        req = queue.get()
        print(f"Processing request ID: {req['id']} with data: {req['data']}")
    else:
        print("The queue is empty.")

def main():
    while True:
        generate_request()  
        process_request()  
        
        exit_command = input("Enter 'exit' to stop the program: ")
        if exit_command.lower() == 'exit':
            print("Finished.")
            break

if __name__ == "__main__":
    main()
