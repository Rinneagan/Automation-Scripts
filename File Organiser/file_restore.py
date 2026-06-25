import os
import shutil
import logging

# === Configuration ===
FOLDER_TO_RESTORE = os.path.expanduser('~') + "/Downloads/Video" if os.name != 'nt' else r"C:\Users\ebene\Downloads\Video"
SINGULAR_FOLDER = os.path.join(FOLDER_TO_RESTORE, "SingularS")
LOG_FILE = os.path.join(FOLDER_TO_RESTORE, "file_restore.log")

# create folder to restore if it doesn't exist to prevent errors when logging setup
os.makedirs(FOLDER_TO_RESTORE, exist_ok=True)

# === Logging Setup ===
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def restore_files():
    # Step 1: Restore from regular prefix folders
    for item in os.listdir(FOLDER_TO_RESTORE):
        item_path = os.path.join(FOLDER_TO_RESTORE, item)
        if os.path.isdir(item_path) and item != "SingularS":
            for file in os.listdir(item_path):
                src = os.path.join(item_path, file)
                dst = os.path.join(FOLDER_TO_RESTORE, file)
                try:
                    shutil.move(src, dst)
                    msg = f"Restored '{file}' from '{item}' to main folder"
                    logging.info(msg)
                    print(f"🔙 {msg}")
                except Exception as e:
                    msg = f"Error restoring '{file}' from '{item}': {e}"
                    logging.error(msg)
                    print(f"❌ {msg}")
            # Delete the empty folder
            try:
                os.rmdir(item_path)
                msg = f"Deleted empty folder '{item}'"
                logging.info(msg)
                print(f"🗑️ {msg}")
            except Exception as e:
                msg = f"Could not delete folder '{item}': {e}"
                logging.warning(msg)
                print(f"⚠️ {msg}")

    # Step 2: Restore from SingularS
    if os.path.exists(SINGULAR_FOLDER):
        for file in os.listdir(SINGULAR_FOLDER):
            src = os.path.join(SINGULAR_FOLDER, file)
            dst = os.path.join(FOLDER_TO_RESTORE, file)
            try:
                shutil.move(src, dst)
                msg = f"Restored singular file '{file}' to main folder"
                logging.info(msg)
                print(f"🔙 {msg}")
            except Exception as e:
                msg = f"Error restoring singular file '{file}': {e}"
                logging.error(msg)
                print(f"❌ {msg}")
        # Delete SingularS folder
        try:
            os.rmdir(SINGULAR_FOLDER)
            msg = "Deleted 'SingularS' folder"
            logging.info(msg)
            print(f"🗑️ {msg}")
        except Exception as e:
            msg = "Could not delete 'SingularS' folder: " + str(e)
            logging.warning(msg)
            print(f"⚠️ {msg}")

if __name__ == "__main__":
    msg_start = "Starting restore operation..."
    logging.info(msg_start)
    print(f"🚀 {msg_start}")
    restore_files()
    msg_end = "Restore operation completed."
    logging.info(msg_end)
    print(f"✅ {msg_end}")
