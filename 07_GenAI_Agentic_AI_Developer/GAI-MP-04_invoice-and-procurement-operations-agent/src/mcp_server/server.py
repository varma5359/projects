from mcp.server.fastmcp import FastMCP
from src.models import InvoiceExtraction, MatchResult, PurchaseOrder, GoodsReceipt
from src.services.cases import prepare_case, prepare_extraction_case
from src.services.repository import lookup_supplier, fetch_purchase_order, fetch_goods_receipt
from src.services.reconciliation import reconcile

server = FastMCP("cedarline-procurement-tools")
READ_ROLES = {"ap", "reviewer", "admin"}
CASE_ROLES = {"ap", "admin"}


def require_role(actor_role: str, allowed: set[str]):
    if actor_role not in allowed:
        raise PermissionError("Actor role is not authorized for this procurement tool")


@server.tool()
def lookup_supplier_mcp(supplier_id: str, actor_role: str = "ap") -> dict:
    """Read-only supplier lookup. Allowed roles: AP, reviewer and admin."""
    require_role(actor_role, READ_ROLES)
    return lookup_supplier(supplier_id)


@server.tool()
def fetch_purchase_order_mcp(po_number: str, supplier_id: str, actor_role: str = "ap") -> dict:
    """Read-only purchase-order lookup. Allowed roles: AP, reviewer and admin."""
    require_role(actor_role, READ_ROLES)
    return fetch_purchase_order(po_number, supplier_id).model_dump(mode="json")


@server.tool()
def fetch_goods_receipt_mcp(po_number: str, supplier_id: str, actor_role: str = "ap") -> dict:
    """Read-only goods-receipt lookup. Allowed roles: AP, reviewer and admin."""
    require_role(actor_role, READ_ROLES)
    return fetch_goods_receipt(po_number, supplier_id).model_dump(mode="json")


@server.tool()
def calculate_invoice_variance_mcp(invoice: dict, purchase_order: dict, goods_receipt: dict, supplier: dict | None = None, actor_role: str = "ap") -> list[dict]:
    """Deterministic reconciliation. This tool never approves or posts a payable."""
    require_role(actor_role, READ_ROLES)
    result = reconcile(
        InvoiceExtraction.model_validate(invoice),
        PurchaseOrder.model_validate(purchase_order),
        GoodsReceipt.model_validate(goods_receipt),
        supplier=supplier,
    )
    return [variance.model_dump(mode="json") for variance in result.variances]


@server.tool()
def create_extraction_exception_case(document_id: str, reason: str, actor_role: str) -> dict:
    """Create a manual-review case when required invoice fields cannot be extracted. AP/admin only."""
    require_role(actor_role, CASE_ROLES)
    return prepare_extraction_case(document_id, reason).model_dump(mode="json")


@server.tool()
def create_exception_case(invoice: dict, match: dict, actor_role: str) -> dict:
    """Create an auditable review case. AP/admin only; never creates a payable."""
    require_role(actor_role, CASE_ROLES)
    validated_invoice = InvoiceExtraction.model_validate(invoice)
    validated_match = MatchResult.model_validate(match)
    return prepare_case(validated_invoice, validated_match).model_dump(mode="json")


if __name__ == "__main__":
    server.run(transport="stdio")
