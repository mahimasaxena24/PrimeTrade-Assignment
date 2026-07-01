from decimal import Decimal, InvalidOperation


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET"}


class ValidationError(Exception):
    pass


def validate_order_input(args):
    errors = []

    symbol = _clean_symbol(args.symbol, errors)
    side = _clean_choice(args.side, "side", VALID_SIDES, errors)
    order_type = _clean_choice(args.order_type, "order type", VALID_ORDER_TYPES, errors)
    quantity = _clean_positive_decimal(args.quantity, "quantity", errors)

    price = None
    if order_type == "LIMIT":
        price = _clean_positive_decimal(args.price, "price", errors)
    elif args.price:
        errors.append("Price is only used for LIMIT orders.")

    stop_price = None
    if order_type == "STOP_MARKET":
        stop_price = _clean_positive_decimal(args.stop_price, "stop price", errors)
    elif args.stop_price:
        errors.append("Stop price is only used for STOP_MARKET orders.")

    if errors:
        raise ValidationError("\n".join(errors))

    return {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": _decimal_to_string(quantity),
        "price": _decimal_to_string(price) if price is not None else None,
        "stop_price": _decimal_to_string(stop_price) if stop_price is not None else None,
    }


def _clean_symbol(value, errors):
    if not value or not value.strip():
        errors.append("Symbol is required. Example: BTCUSDT.")
        return None

    symbol = value.strip().upper()
    if not symbol.isalnum():
        errors.append("Symbol should contain only letters and numbers. Example: BTCUSDT.")
        return None

    return symbol


def _clean_choice(value, field_name, allowed_values, errors):
    if not value or not value.strip():
        errors.append(f"{field_name.capitalize()} is required.")
        return None

    cleaned_value = value.strip().upper()
    if cleaned_value not in allowed_values:
        choices = ", ".join(sorted(allowed_values))
        errors.append(f"{field_name.capitalize()} must be one of: {choices}.")
        return None

    return cleaned_value


def _clean_positive_decimal(value, field_name, errors):
    if value is None or str(value).strip() == "":
        errors.append(f"{field_name.capitalize()} is required.")
        return None

    try:
        number = Decimal(str(value).strip())
    except InvalidOperation:
        errors.append(f"{field_name.capitalize()} must be a valid number.")
        return None

    if number <= 0:
        errors.append(f"{field_name.capitalize()} must be greater than zero.")
        return None

    return number


def _decimal_to_string(value):
    return format(value, "f")
