import os
import shutil
import logging

# === Configuration ===
FOLDER_TO_RESTORE = r"C:\Users\ebene\Downloads\Video"
SINGULAR_FOLDER = os.path.join(FOLDER_TO_RESTORE, "SingularS")
LOG_FILE = os.path.join(FOLDER_TO_RESTORE, "file_restore.log")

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
                    msg_restore = f"Restored '{file}' from '{item}' to main folder"
                    logging.info(msg_restore)
                    print(f"↩️  {msg_restore}")
                except Exception as e:
                    msg_err = f"Error restoring '{file}' from '{item}': {e}"
                    logging.error(msg_err)
                    print(f"🛑 {msg_err}")
            # Delete the empty folder
            try:
                os.rmdir(item_path)
                msg_del = f"Deleted empty folder '{item}'"
                logging.info(msg_del)
                print(f"🗑️  {msg_del}")
            except Exception as e:
                msg_warn = f"Could not delete folder '{item}': {e}"
                logging.warning(msg_warn)
                print(f"⚠️  {msg_warn}")

    # Step 2: Restore from SingularS
    if os.path.exists(SINGULAR_FOLDER):
        for file in os.listdir(SINGULAR_FOLDER):
            src = os.path.join(SINGULAR_FOLDER, file)
            dst = os.path.join(FOLDER_TO_RESTORE, file)
            try:
                shutil.move(src, dst)
                msg_restore_sing = f"Restored singular file '{file}' to main folder"
                logging.info(msg_restore_sing)
                print(f"↩️  {msg_restore_sing}")
            except Exception as e:
                msg_err = f"Error restoring singular file '{file}': {e}"
                logging.error(msg_err)
                print(f"🛑 {msg_err}")
        # Delete SingularS folder
        try:
            os.rmdir(SINGULAR_FOLDER)
            msg_del_sing = "Deleted 'SingularS' folder"
            logging.info(msg_del_sing)
            print(f"🗑️  {msg_del_sing}")
        except Exception as e:
            msg_warn = "Could not delete 'SingularS' folder: " + str(e)
            logging.warning(msg_warn)
            print(f"⚠️  {msg_warn}")

if __name__ == "__main__":
    msg_start = "Starting restore operation..."
    logging.info(msg_start)
    print(f"▶️  {msg_start}")
    restore_files()
    msg_end = "Restore operation completed."
    logging.info(msg_end)
    print(f"✅ {msg_end}")
