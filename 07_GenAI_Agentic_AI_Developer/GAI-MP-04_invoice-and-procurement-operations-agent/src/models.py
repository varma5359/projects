from datetime import date
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel,Field,ConfigDict
class InvoiceLine(BaseModel):
 description:str
 item_code:str|None=None
 quantity:Decimal=Field(ge=0)
 unit_price:Decimal=Field(ge=0)
 tax_rate:Decimal=Field(default=Decimal("0"),ge=0,le=100)
 line_total:Decimal=Field(ge=0)
class InvoiceExtraction(BaseModel):
 model_config=ConfigDict(extra="forbid")
 supplier_id:str
 supplier_name:str
 invoice_number:str
 invoice_date:date
 currency:str=Field(min_length=3,max_length=3)
 po_number:str
 line_items:list[InvoiceLine]=Field(min_length=1)
 subtotal:Decimal=Field(ge=0)
 tax_total:Decimal=Field(ge=0)
 total:Decimal=Field(ge=0)
 source_document:str
 source_page:int=Field(default=1,ge=1)
 confidence:float=Field(ge=0,le=1)
 evidence:dict[str,str]=Field(default_factory=dict)
class PurchaseOrderLine(BaseModel):
 item_code:str
 description:str
 quantity:Decimal
 unit_price:Decimal
 tax_rate:Decimal
class PurchaseOrder(BaseModel):
 po_number:str
 supplier_id:str
 currency:str
 lines:list[PurchaseOrderLine]
class GoodsReceiptLine(BaseModel):
 item_code:str
 received_quantity:Decimal
class GoodsReceipt(BaseModel):
 receipt_number:str
 po_number:str
 supplier_id:str
 lines:list[GoodsReceiptLine]
class Variance(BaseModel):
 code:str
 severity:Literal["low","medium","high"]
 message:str
 invoice_value:str|None=None
 reference_value:str|None=None
class MatchResult(BaseModel):
 invoice_number:str
 status:Literal["matched","exception"]
 duplicate:bool
 variances:list[Variance]
 confidence:float
 source_document:str
class ApprovalCase(BaseModel):
 case_id:str
 invoice_number:str
 supplier_id:str
 status:Literal["review_required","approved","rejected","payable_prepared"]
 reasons:list[str]
 evidence:dict
 idempotency_key:str
class IntakeRequest(BaseModel):
 document_id:str=Field(min_length=1)
class ReviewRequest(BaseModel):
 decision:Literal["approve","reject"]
 reviewer_id:str=Field(min_length=1)
