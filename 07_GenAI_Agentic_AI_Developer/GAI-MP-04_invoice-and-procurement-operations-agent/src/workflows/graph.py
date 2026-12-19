from typing import TypedDict
from langgraph.graph import StateGraph,START,END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt,Command
from src.services.repository import find_invoice
from src.mcp_client.client import call_tool_sync
from src.services.extraction import extract_invoice
from src.services.reconciliation import reconcile
from src.services.cases import prepare_case,review_case
from src.agents.model import explain_exceptions
from src.models import InvoiceExtraction,MatchResult,PurchaseOrder,GoodsReceipt
class ProcurementState(TypedDict,total=False):
 document_id:str
 actor_role:str
 invoice:dict
 match:dict
 approval_case:dict
 explanation:str
 result:dict
def extract_node(state):
 invoice=extract_invoice(state["document_id"],find_invoice(state["document_id"]))
 return {"invoice":invoice.model_dump(mode="json")}
def validate_node(state):
 invoice=InvoiceExtraction.model_validate(state["invoice"])
 return {"invoice":invoice.model_dump(mode="json")}
def _tool_data(result):
 if getattr(result,"isError",False):raise RuntimeError("Procurement MCP tool returned an error")
 data=getattr(result,"structuredContent",None)
 if data is not None:return data
 import json
 for item in getattr(result,"content",[]):
  if getattr(item,"text",None):
   value=json.loads(item.text)
   return value.get("result",value) if isinstance(value,dict) else value
 raise RuntimeError("MCP tool returned no structured result")
def reconcile_node(state):
 invoice=InvoiceExtraction.model_validate(state["invoice"])
 supplier=_tool_data(call_tool_sync("lookup_supplier_mcp",{"supplier_id":invoice.supplier_id}))
 po=PurchaseOrder.model_validate(_tool_data(call_tool_sync("fetch_purchase_order_mcp",{"po_number":invoice.po_number,"supplier_id":invoice.supplier_id})))
 receipt=GoodsReceipt.model_validate(_tool_data(call_tool_sync("fetch_goods_receipt_mcp",{"po_number":invoice.po_number,"supplier_id":invoice.supplier_id})))
 if supplier["supplier_id"]!=invoice.supplier_id:raise ValueError("Supplier lookup did not match invoice")
 return {"match":reconcile(invoice,po,receipt).model_dump(mode="json")}
def exception_node(state):
 invoice=InvoiceExtraction.model_validate(state["invoice"]);match=MatchResult.model_validate(state["match"])
 explanation=explain_exceptions(invoice,[v.model_dump(mode="json") for v in match.variances]) if match.variances else "Invoice matches PO and receipt. Reviewer approval is still required."
 case=prepare_case(invoice,match)
 return {"explanation":explanation,"approval_case":case.model_dump(mode="json")}
def review_node(state):
 decision=interrupt({"kind":"invoice_approval","case":state["approval_case"],"explanation":state["explanation"],"message":"Reviewer decision required. Approval prepares a local payable draft only; no payment or supplier message is sent."})
 return {"result":{"decision":decision["decision"],"reviewer_id":decision["reviewer_id"],"case_id":state["approval_case"]["case_id"]}}
def finalize_node(state):
 invoice=InvoiceExtraction.model_validate(state["invoice"]);r=state["result"]
 case=review_case(r["case_id"],r["reviewer_id"],r["decision"],invoice)
 return {"result":{**r,"case":case.model_dump(mode="json"),"note":"No payment was initiated and no supplier communication was sent."}}
def build_workflow():
 graph=StateGraph(ProcurementState)
 for name,node in [("extract",extract_node),("validate",validate_node),("reconcile",reconcile_node),("exception",exception_node),("review",review_node),("finalize",finalize_node)]:graph.add_node(name,node)
 graph.add_edge(START,"extract");graph.add_edge("extract","validate");graph.add_edge("validate","reconcile");graph.add_edge("reconcile","exception");graph.add_edge("exception","review");graph.add_edge("review","finalize");graph.add_edge("finalize",END)
 return graph.compile(checkpointer=MemorySaver())
workflow=build_workflow()
def process_invoice(document_id,thread_id,actor_role="ap"):
 if actor_role not in {"ap","reviewer","admin"}:raise PermissionError("Role not allowed")
 return workflow.invoke({"document_id":document_id,"actor_role":actor_role},config={"configurable":{"thread_id":thread_id}})
def resume_invoice(thread_id,decision,reviewer_id,actor_role):
 if actor_role not in {"reviewer","admin"}:raise PermissionError("Reviewer role required")
 if decision not in {"approve","reject"}:raise ValueError("Invalid decision")
 return workflow.invoke(Command(resume={"decision":decision,"reviewer_id":reviewer_id}),config={"configurable":{"thread_id":thread_id}})
