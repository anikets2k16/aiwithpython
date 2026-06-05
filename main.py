import subprocess

def run_demo(choice: str):
    demos = {
        "1": "assignment_3a_basic_gradio_chat_NEW.py",
        "2": "assignment_3b_advanced_gradio_chat_NEW.py",
        "3": "assignment_2_multimodal_messages.py",  # if you want to test message builder directly
    }
    if choice in demos:
        subprocess.run(["python3", demos[choice]])
    else:
        print("Invalid choice. Please select a number between 1 and 3.")

def main():
    print("\n=== Hugging Face / OpenRouter Demo Menu ===")
    print("1. Basic Gradio Chat")
    print("2. Advanced Gradio Chat")
    print("3. Multimodal Message Builder")
    choice = input("\nEnter the number of the demo you want to run: ")
    run_demo(choice)

if __name__ == "__main__":
    main()
