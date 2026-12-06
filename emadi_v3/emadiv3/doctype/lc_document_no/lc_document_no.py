# Copyright (c) 2026, Tech Ventures and contributors
# For license information, please see license.txt
#
# "LC Document No" is the target of the LC Document No custom Link fields on Purchase Taxes and Charges (Purchase
# Order / Purchase Receipt / Purchase Invoice taxes), Purchase Receipt Item and Journal Entry Account. The custom
# fields were shipped without this DocType, so opening those documents failed.

from frappe.model.document import Document


class LCDocumentNo(Document):
	pass
