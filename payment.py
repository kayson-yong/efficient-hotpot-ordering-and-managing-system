import csv
import os
from datetime import datetime


class PaymentProcessor:
    def __init__(self, base_dir=None):
        self.base_dir = os.path.dirname(os.path.abspath(
            __file__)) if base_dir is None else base_dir
        self.payments_file = os.path.join(
            self.base_dir, "data", "payments.txt")
        self.orders_file = os.path.join(self.base_dir, "data", "orders.txt")
        self.users_file = os.path.join(self.base_dir, "data", "users.txt")

        os.makedirs(os.path.dirname(self.payments_file), exist_ok=True)
        self._ensure_file(self.payments_file, [
            "payment_id",
            "order_id",
            "username",
            "amount",
            "payment_method",
            "date",
            "time",
            "points_gained",
        ])
        self._ensure_file(self.orders_file, [
            "order_id",
            "username",
            "order_type",
            "items",
            "total",
            "payment_method",
            "date",
            "time",
            "status",
        ])

    def _ensure_file(self, file_path, header):
        if not os.path.exists(file_path):
            with open(file_path, "w", newline="") as file:
                writer = csv.writer(file, lineterminator="\n")
                writer.writerow(header)
        else:
            with open(file_path, "r") as file:
                content = file.read()
            if content and not content.endswith("\n"):
                with open(file_path, "a") as file:
                    file.write("\n")

    def _update_user_points(self, username, points):
        if not username or username.lower() == "guest":
            return False

        if not os.path.exists(self.users_file):
            return False

        updated = False
        lines = []
        with open(self.users_file, "r", encoding="utf-8") as file:
            for line in file:
                stripped = line.strip()
                if not stripped:
                    lines.append(line)
                    continue

                if stripped.lower().startswith("username,"):
                    lines.append(line)
                    continue

                parts = [part.strip() for part in stripped.split(",")]
                if len(parts) < 5:
                    lines.append(line)
                    continue

                if parts[0] == username:
                    try:
                        current_points = int(parts[4])
                    except ValueError:
                        current_points = 0
                    parts[4] = str(current_points + points)
                    line = ",".join(parts) + "\n"
                    updated = True
                lines.append(line)

        if updated:
            with open(self.users_file, "w", encoding="utf-8") as file:
                file.writelines(lines)

        return updated

    def available_payment_methods(self):
        return [
            "Cash",
            "Credit Card",
            "Debit Card",
            "Wallet",
            "Touch 'n Go",
            "Boost",
        ]

    def _timestamp(self):
        now = datetime.now()
        return now.strftime("%Y-%m-%d"), now.strftime("%H:%M:%S")

    def _generate_order_id(self):
        now = datetime.now()
        return f"ORD{now.strftime('%Y%m%d%H%M%S')}{now.microsecond:06d}"

    def _generate_payment_id(self):
        now = datetime.now()
        return f"PAY{now.strftime('%Y%m%d%H%M%S')}{now.microsecond:06d}"

    def process_payment(self, username, amount, payment_method, order_items, order_type="Dine-in", card_details=None):
        if amount <= 0:
            return {
                "status": "failed",
                "message": "The cart total must be greater than zero before payment can be processed.",
            }

        if payment_method not in self.available_payment_methods():
            return {
                "status": "failed",
                "message": f"Unsupported payment method: {payment_method}",
            }

        points_awarded = 0
        if order_type != "Wallet Top-Up" and username and username.lower() != "guest":
            points_awarded = int(amount // 50)

        order_id = self._generate_order_id()
        payment_id = self._generate_payment_id()
        date, time = self._timestamp()

        order_items_text = "; ".join(
            f"{item['Name']} x{item['Quantity']}" for item in order_items.values()
        )

        order_record = [
            order_id,
            username or "guest",
            order_type,
            order_items_text,
            f"{amount:.2f}",
            payment_method,
            date,
            time,
            "PAID",
        ]

        payment_record = [
            payment_id,
            order_id,
            username or "guest",
            f"{amount:.2f}",
            payment_method,
            date,
            time,
            str(points_awarded),
        ]

        with open(self.orders_file, "a", newline="") as order_file:
            writer = csv.writer(order_file, lineterminator="\n")
            writer.writerow(order_record)

        with open(self.payments_file, "a", newline="") as payment_file:
            writer = csv.writer(payment_file, lineterminator="\n")
            writer.writerow(payment_record)

        points_message = ""
        if points_awarded > 0 and self._update_user_points(username, points_awarded):
            points_message = f" You have earned {points_awarded} loyalty point{'s' if points_awarded != 1 else ''}."

        return {
            "status": "success",
            "order_id": order_id,
            "payment_id": payment_id,
            "payment_method": payment_method,
            "amount": amount,
            "points_gained": points_awarded,
            "message": (
                f"Payment of RM{amount:.2f} processed successfully via {payment_method}. "
                f"Order {order_id} has been recorded.{points_message}"
            ),
        }
        
