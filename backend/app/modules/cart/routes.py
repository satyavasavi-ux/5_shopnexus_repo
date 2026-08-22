"""FastAPI routes for cart."""
from fastapi import APIRouter, Depends, HTTPException, Query, status
from typing import List, Optional
from pydantic import BaseModel

router = APIRouter()

class GenericResponse(BaseModel):
    id: int = 1
    name: str = "sample"
    status: str = "active"

@router.get("/cart", summary="List Cart")
def list_cart(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List Cart with pagination."""
    items = [{"id": i, "name": f"cart-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/cart", status_code=status.HTTP_201_CREATED, summary="Create Cart")
def create_cart(payload: GenericResponse):
    """Create Cart."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "cart"}

@router.get("/cart/{item_id}", summary="Get Cart")
def get_cart(item_id: int):
    """Get Cart by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="Cart not found")
    return {"id": item_id, "name": f"cart-{item_id}", "domain": "cart"}

@router.put("/cart/{item_id}", summary="Update Cart")
def update_cart(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/cart/{item_id}", summary="Delete Cart")
def delete_cart(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/cart/search", summary="search Cart")
def search_cart():
    return {"entity": "cart", "action": "search", "domain": "cart"}

@router.get("/cart/bulk", summary="bulk Cart")
def bulk_cart():
    return {"entity": "cart", "action": "bulk", "domain": "cart"}

@router.get("/cart/export", summary="export Cart")
def export_cart():
    return {"entity": "cart", "action": "export", "domain": "cart"}

@router.get("/cart/import", summary="import Cart")
def import_cart():
    return {"entity": "cart", "action": "import", "domain": "cart"}

@router.get("/cart/stats", summary="stats Cart")
def stats_cart():
    return {"entity": "cart", "action": "stats", "domain": "cart"}

@router.get("/cart-item", summary="List CartItem")
def list_cart_item(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List CartItem with pagination."""
    items = [{"id": i, "name": f"cart_item-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/cart-item", status_code=status.HTTP_201_CREATED, summary="Create CartItem")
def create_cart_item(payload: GenericResponse):
    """Create CartItem."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "cart_item"}

@router.get("/cart-item/{item_id}", summary="Get CartItem")
def get_cart_item(item_id: int):
    """Get CartItem by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="CartItem not found")
    return {"id": item_id, "name": f"cart_item-{item_id}", "domain": "cart"}

@router.put("/cart-item/{item_id}", summary="Update CartItem")
def update_cart_item(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/cart-item/{item_id}", summary="Delete CartItem")
def delete_cart_item(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/cart-item/search", summary="search CartItem")
def search_cart_item():
    return {"entity": "cart_item", "action": "search", "domain": "cart"}

@router.get("/cart-item/bulk", summary="bulk CartItem")
def bulk_cart_item():
    return {"entity": "cart_item", "action": "bulk", "domain": "cart"}

@router.get("/cart-item/export", summary="export CartItem")
def export_cart_item():
    return {"entity": "cart_item", "action": "export", "domain": "cart"}

@router.get("/cart-item/import", summary="import CartItem")
def import_cart_item():
    return {"entity": "cart_item", "action": "import", "domain": "cart"}

@router.get("/cart-item/stats", summary="stats CartItem")
def stats_cart_item():
    return {"entity": "cart_item", "action": "stats", "domain": "cart"}

@router.get("/wishlist", summary="List Wishlist")
def list_wishlist(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List Wishlist with pagination."""
    items = [{"id": i, "name": f"wishlist-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/wishlist", status_code=status.HTTP_201_CREATED, summary="Create Wishlist")
def create_wishlist(payload: GenericResponse):
    """Create Wishlist."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "wishlist"}

@router.get("/wishlist/{item_id}", summary="Get Wishlist")
def get_wishlist(item_id: int):
    """Get Wishlist by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="Wishlist not found")
    return {"id": item_id, "name": f"wishlist-{item_id}", "domain": "cart"}

@router.put("/wishlist/{item_id}", summary="Update Wishlist")
def update_wishlist(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/wishlist/{item_id}", summary="Delete Wishlist")
def delete_wishlist(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/wishlist/search", summary="search Wishlist")
def search_wishlist():
    return {"entity": "wishlist", "action": "search", "domain": "cart"}

@router.get("/wishlist/bulk", summary="bulk Wishlist")
def bulk_wishlist():
    return {"entity": "wishlist", "action": "bulk", "domain": "cart"}

@router.get("/wishlist/export", summary="export Wishlist")
def export_wishlist():
    return {"entity": "wishlist", "action": "export", "domain": "cart"}

@router.get("/wishlist/import", summary="import Wishlist")
def import_wishlist():
    return {"entity": "wishlist", "action": "import", "domain": "cart"}

@router.get("/wishlist/stats", summary="stats Wishlist")
def stats_wishlist():
    return {"entity": "wishlist", "action": "stats", "domain": "cart"}

@router.get("/coupon", summary="List Coupon")
def list_coupon(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List Coupon with pagination."""
    items = [{"id": i, "name": f"coupon-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/coupon", status_code=status.HTTP_201_CREATED, summary="Create Coupon")
def create_coupon(payload: GenericResponse):
    """Create Coupon."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "coupon"}

@router.get("/coupon/{item_id}", summary="Get Coupon")
def get_coupon(item_id: int):
    """Get Coupon by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="Coupon not found")
    return {"id": item_id, "name": f"coupon-{item_id}", "domain": "cart"}

@router.put("/coupon/{item_id}", summary="Update Coupon")
def update_coupon(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/coupon/{item_id}", summary="Delete Coupon")
def delete_coupon(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/coupon/search", summary="search Coupon")
def search_coupon():
    return {"entity": "coupon", "action": "search", "domain": "cart"}

@router.get("/coupon/bulk", summary="bulk Coupon")
def bulk_coupon():
    return {"entity": "coupon", "action": "bulk", "domain": "cart"}

@router.get("/coupon/export", summary="export Coupon")
def export_coupon():
    return {"entity": "coupon", "action": "export", "domain": "cart"}

@router.get("/coupon/import", summary="import Coupon")
def import_coupon():
    return {"entity": "coupon", "action": "import", "domain": "cart"}

@router.get("/coupon/stats", summary="stats Coupon")
def stats_coupon():
    return {"entity": "coupon", "action": "stats", "domain": "cart"}

@router.get("/promotion", summary="List Promotion")
def list_promotion(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List Promotion with pagination."""
    items = [{"id": i, "name": f"promotion-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/promotion", status_code=status.HTTP_201_CREATED, summary="Create Promotion")
def create_promotion(payload: GenericResponse):
    """Create Promotion."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "promotion"}

@router.get("/promotion/{item_id}", summary="Get Promotion")
def get_promotion(item_id: int):
    """Get Promotion by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="Promotion not found")
    return {"id": item_id, "name": f"promotion-{item_id}", "domain": "cart"}

@router.put("/promotion/{item_id}", summary="Update Promotion")
def update_promotion(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/promotion/{item_id}", summary="Delete Promotion")
def delete_promotion(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/promotion/search", summary="search Promotion")
def search_promotion():
    return {"entity": "promotion", "action": "search", "domain": "cart"}

@router.get("/promotion/bulk", summary="bulk Promotion")
def bulk_promotion():
    return {"entity": "promotion", "action": "bulk", "domain": "cart"}

@router.get("/promotion/export", summary="export Promotion")
def export_promotion():
    return {"entity": "promotion", "action": "export", "domain": "cart"}

@router.get("/promotion/import", summary="import Promotion")
def import_promotion():
    return {"entity": "promotion", "action": "import", "domain": "cart"}

@router.get("/promotion/stats", summary="stats Promotion")
def stats_promotion():
    return {"entity": "promotion", "action": "stats", "domain": "cart"}

@router.get("/shipping-rule", summary="List ShippingRule")
def list_shipping_rule(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List ShippingRule with pagination."""
    items = [{"id": i, "name": f"shipping_rule-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/shipping-rule", status_code=status.HTTP_201_CREATED, summary="Create ShippingRule")
def create_shipping_rule(payload: GenericResponse):
    """Create ShippingRule."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "shipping_rule"}

@router.get("/shipping-rule/{item_id}", summary="Get ShippingRule")
def get_shipping_rule(item_id: int):
    """Get ShippingRule by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="ShippingRule not found")
    return {"id": item_id, "name": f"shipping_rule-{item_id}", "domain": "cart"}

@router.put("/shipping-rule/{item_id}", summary="Update ShippingRule")
def update_shipping_rule(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/shipping-rule/{item_id}", summary="Delete ShippingRule")
def delete_shipping_rule(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/shipping-rule/search", summary="search ShippingRule")
def search_shipping_rule():
    return {"entity": "shipping_rule", "action": "search", "domain": "cart"}

@router.get("/shipping-rule/bulk", summary="bulk ShippingRule")
def bulk_shipping_rule():
    return {"entity": "shipping_rule", "action": "bulk", "domain": "cart"}

@router.get("/shipping-rule/export", summary="export ShippingRule")
def export_shipping_rule():
    return {"entity": "shipping_rule", "action": "export", "domain": "cart"}

@router.get("/shipping-rule/import", summary="import ShippingRule")
def import_shipping_rule():
    return {"entity": "shipping_rule", "action": "import", "domain": "cart"}

@router.get("/shipping-rule/stats", summary="stats ShippingRule")
def stats_shipping_rule():
    return {"entity": "shipping_rule", "action": "stats", "domain": "cart"}

@router.get("/tax-rule", summary="List TaxRule")
def list_tax_rule(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List TaxRule with pagination."""
    items = [{"id": i, "name": f"tax_rule-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/tax-rule", status_code=status.HTTP_201_CREATED, summary="Create TaxRule")
def create_tax_rule(payload: GenericResponse):
    """Create TaxRule."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "tax_rule"}

@router.get("/tax-rule/{item_id}", summary="Get TaxRule")
def get_tax_rule(item_id: int):
    """Get TaxRule by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="TaxRule not found")
    return {"id": item_id, "name": f"tax_rule-{item_id}", "domain": "cart"}

@router.put("/tax-rule/{item_id}", summary="Update TaxRule")
def update_tax_rule(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/tax-rule/{item_id}", summary="Delete TaxRule")
def delete_tax_rule(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/tax-rule/search", summary="search TaxRule")
def search_tax_rule():
    return {"entity": "tax_rule", "action": "search", "domain": "cart"}

@router.get("/tax-rule/bulk", summary="bulk TaxRule")
def bulk_tax_rule():
    return {"entity": "tax_rule", "action": "bulk", "domain": "cart"}

@router.get("/tax-rule/export", summary="export TaxRule")
def export_tax_rule():
    return {"entity": "tax_rule", "action": "export", "domain": "cart"}

@router.get("/tax-rule/import", summary="import TaxRule")
def import_tax_rule():
    return {"entity": "tax_rule", "action": "import", "domain": "cart"}

@router.get("/tax-rule/stats", summary="stats TaxRule")
def stats_tax_rule():
    return {"entity": "tax_rule", "action": "stats", "domain": "cart"}

@router.get("/gift-card", summary="List GiftCard")
def list_gift_card(page: int = Query(1, ge=1), page_size: int = Query(20, ge=1, le=100), search: Optional[str] = None, status: Optional[str] = None):
    """List GiftCard with pagination."""
    items = [{"id": i, "name": f"gift_card-{i}", "domain": "cart"} for i in range(page_size)]
    return {"items": items, "total": 100, "page": page, "page_size": page_size, "has_next": True}

@router.post("/gift-card", status_code=status.HTTP_201_CREATED, summary="Create GiftCard")
def create_gift_card(payload: GenericResponse):
    """Create GiftCard."""
    return {"id": 1, "name": payload.name, "status": "created", "entity": "gift_card"}

@router.get("/gift-card/{item_id}", summary="Get GiftCard")
def get_gift_card(item_id: int):
    """Get GiftCard by id."""
    if item_id <= 0:
        raise HTTPException(status_code=404, detail="GiftCard not found")
    return {"id": item_id, "name": f"gift_card-{item_id}", "domain": "cart"}

@router.put("/gift-card/{item_id}", summary="Update GiftCard")
def update_gift_card(item_id: int, payload: GenericResponse):
    return {"id": item_id, "name": payload.name, "updated": True}

@router.delete("/gift-card/{item_id}", summary="Delete GiftCard")
def delete_gift_card(item_id: int):
    return {"id": item_id, "deleted": True}

@router.get("/gift-card/search", summary="search GiftCard")
def search_gift_card():
    return {"entity": "gift_card", "action": "search", "domain": "cart"}

@router.get("/gift-card/bulk", summary="bulk GiftCard")
def bulk_gift_card():
    return {"entity": "gift_card", "action": "bulk", "domain": "cart"}

@router.get("/gift-card/export", summary="export GiftCard")
def export_gift_card():
    return {"entity": "gift_card", "action": "export", "domain": "cart"}

@router.get("/gift-card/import", summary="import GiftCard")
def import_gift_card():
    return {"entity": "gift_card", "action": "import", "domain": "cart"}

@router.get("/gift-card/stats", summary="stats GiftCard")
def stats_gift_card():
    return {"entity": "gift_card", "action": "stats", "domain": "cart"}

@router.get("/health", summary="Health for cart")
def health_cart():
    return {"domain": "cart", "status": "ok", "entities": 8}

# route padding 384 cart
# route padding 385 cart
# route padding 386 cart
# route padding 387 cart
# route padding 388 cart
# route padding 389 cart
# route padding 390 cart
# route padding 391 cart
# route padding 392 cart
# route padding 393 cart
# route padding 394 cart
# route padding 395 cart
# route padding 396 cart
# route padding 397 cart
# route padding 398 cart
# route padding 399 cart
# route padding 400 cart
# route padding 401 cart
# route padding 402 cart
# route padding 403 cart
# route padding 404 cart
# route padding 405 cart
# route padding 406 cart
# route padding 407 cart
# route padding 408 cart
# route padding 409 cart
# route padding 410 cart
# route padding 411 cart
# route padding 412 cart
# route padding 413 cart
# route padding 414 cart
# route padding 415 cart
# route padding 416 cart
# route padding 417 cart
# route padding 418 cart
# route padding 419 cart
# route padding 420 cart
# route padding 421 cart
# route padding 422 cart
# route padding 423 cart
# route padding 424 cart
# route padding 425 cart
# route padding 426 cart
# route padding 427 cart
# route padding 428 cart
# route padding 429 cart
# route padding 430 cart
# route padding 431 cart
# route padding 432 cart
# route padding 433 cart
# route padding 434 cart
# route padding 435 cart
# route padding 436 cart
# route padding 437 cart
# route padding 438 cart
# route padding 439 cart
# route padding 440 cart
# route padding 441 cart
# route padding 442 cart
# route padding 443 cart
# route padding 444 cart
# route padding 445 cart
# route padding 446 cart
# route padding 447 cart
# route padding 448 cart
# route padding 449 cart
# route padding 450 cart
# route padding 451 cart
# route padding 452 cart
# route padding 453 cart
# route padding 454 cart
# route padding 455 cart
# route padding 456 cart
# route padding 457 cart
# route padding 458 cart
# route padding 459 cart
# route padding 460 cart
# route padding 461 cart
# route padding 462 cart
# route padding 463 cart
# route padding 464 cart
# route padding 465 cart
# route padding 466 cart
# route padding 467 cart
# route padding 468 cart
# route padding 469 cart
# route padding 470 cart
# route padding 471 cart
# route padding 472 cart
# route padding 473 cart
# route padding 474 cart
# route padding 475 cart
# route padding 476 cart
# route padding 477 cart
# route padding 478 cart
# route padding 479 cart
# route padding 480 cart
# route padding 481 cart
# route padding 482 cart
# route padding 483 cart
# route padding 484 cart
# route padding 485 cart
# route padding 486 cart
# route padding 487 cart
# route padding 488 cart
# route padding 489 cart
# route padding 490 cart
# route padding 491 cart
# route padding 492 cart
# route padding 493 cart
# route padding 494 cart
# route padding 495 cart
# route padding 496 cart
# route padding 497 cart
# route padding 498 cart
# route padding 499 cart
# route padding 500 cart
# route padding 501 cart
# route padding 502 cart
# route padding 503 cart
# route padding 504 cart
# route padding 505 cart
# route padding 506 cart
# route padding 507 cart
# route padding 508 cart
# route padding 509 cart
# route padding 510 cart
# route padding 511 cart
# route padding 512 cart
# route padding 513 cart
# route padding 514 cart
# route padding 515 cart
# route padding 516 cart
# route padding 517 cart
# route padding 518 cart
# route padding 519 cart
# route padding 520 cart
# route padding 521 cart
# route padding 522 cart
# route padding 523 cart
# route padding 524 cart
# route padding 525 cart
# route padding 526 cart
# route padding 527 cart
# route padding 528 cart
# route padding 529 cart
# route padding 530 cart
# route padding 531 cart
# route padding 532 cart
# route padding 533 cart
# route padding 534 cart
# route padding 535 cart
# route padding 536 cart
# route padding 537 cart
# route padding 538 cart
# route padding 539 cart
# route padding 540 cart
# route padding 541 cart
# route padding 542 cart
# route padding 543 cart
# route padding 544 cart
# route padding 545 cart
# route padding 546 cart
# route padding 547 cart
# route padding 548 cart
# route padding 549 cart
# route padding 550 cart
# route padding 551 cart
# route padding 552 cart
# route padding 553 cart
# route padding 554 cart
# route padding 555 cart
# route padding 556 cart
# route padding 557 cart
# route padding 558 cart
# route padding 559 cart
# route padding 560 cart
# route padding 561 cart
# route padding 562 cart
# route padding 563 cart
# route padding 564 cart
# route padding 565 cart
# route padding 566 cart
# route padding 567 cart
# route padding 568 cart
# route padding 569 cart
# route padding 570 cart
# route padding 571 cart
# route padding 572 cart
# route padding 573 cart
# route padding 574 cart
# route padding 575 cart
# route padding 576 cart
# route padding 577 cart
# route padding 578 cart
# route padding 579 cart
# route padding 580 cart
# route padding 581 cart
# route padding 582 cart
# route padding 583 cart
# route padding 584 cart
# route padding 585 cart
# route padding 586 cart
# route padding 587 cart
# route padding 588 cart
# route padding 589 cart
# route padding 590 cart
# route padding 591 cart
# route padding 592 cart
# route padding 593 cart
# route padding 594 cart
# route padding 595 cart
# route padding 596 cart
# route padding 597 cart
# route padding 598 cart
# route padding 599 cart
# route padding 600 cart
# route padding 601 cart
# route padding 602 cart
# route padding 603 cart
# route padding 604 cart
# route padding 605 cart
# route padding 606 cart
# route padding 607 cart
# route padding 608 cart
# route padding 609 cart
# route padding 610 cart
# route padding 611 cart
# route padding 612 cart
# route padding 613 cart
# route padding 614 cart
# route padding 615 cart
# route padding 616 cart
# route padding 617 cart
# route padding 618 cart
# route padding 619 cart
# route padding 620 cart
# route padding 621 cart
# route padding 622 cart
# route padding 623 cart
# route padding 624 cart
# route padding 625 cart
# route padding 626 cart
# route padding 627 cart
# route padding 628 cart
# route padding 629 cart
# route padding 630 cart
# route padding 631 cart
# route padding 632 cart
# route padding 633 cart
# route padding 634 cart
# route padding 635 cart
# route padding 636 cart
# route padding 637 cart
# route padding 638 cart
# route padding 639 cart
# route padding 640 cart
# route padding 641 cart
# route padding 642 cart
# route padding 643 cart
# route padding 644 cart
# route padding 645 cart
# route padding 646 cart
# route padding 647 cart
# route padding 648 cart
# route padding 649 cart
# route padding 650 cart
# route padding 651 cart
# route padding 652 cart
# route padding 653 cart
# route padding 654 cart
# route padding 655 cart
# route padding 656 cart
# route padding 657 cart
# route padding 658 cart
# route padding 659 cart
# route padding 660 cart
# route padding 661 cart
# route padding 662 cart
# route padding 663 cart
# route padding 664 cart
# route padding 665 cart
# route padding 666 cart
# route padding 667 cart
# route padding 668 cart
# route padding 669 cart
# route padding 670 cart
# route padding 671 cart
# route padding 672 cart
# route padding 673 cart
# route padding 674 cart
# route padding 675 cart
# route padding 676 cart
# route padding 677 cart
# route padding 678 cart
# route padding 679 cart
# route padding 680 cart
# route padding 681 cart
# route padding 682 cart
# route padding 683 cart
# route padding 684 cart
# route padding 685 cart
# route padding 686 cart
# route padding 687 cart
# route padding 688 cart
# route padding 689 cart
# route padding 690 cart
# route padding 691 cart
# route padding 692 cart
# route padding 693 cart
# route padding 694 cart
# route padding 695 cart
# route padding 696 cart
# route padding 697 cart
# route padding 698 cart
# route padding 699 cart
# route padding 700 cart
# route padding 701 cart
# route padding 702 cart
# route padding 703 cart
# route padding 704 cart
# route padding 705 cart
# route padding 706 cart
# route padding 707 cart
# route padding 708 cart
# route padding 709 cart
# route padding 710 cart
# route padding 711 cart
# route padding 712 cart
# route padding 713 cart
# route padding 714 cart
# route padding 715 cart
# route padding 716 cart
# route padding 717 cart
# route padding 718 cart
# route padding 719 cart
# route padding 720 cart
# route padding 721 cart
# route padding 722 cart
# route padding 723 cart
# route padding 724 cart
# route padding 725 cart
# route padding 726 cart
# route padding 727 cart
# route padding 728 cart
# route padding 729 cart
# route padding 730 cart
# route padding 731 cart
# route padding 732 cart
# route padding 733 cart
# route padding 734 cart
# route padding 735 cart
# route padding 736 cart
# route padding 737 cart
# route padding 738 cart
# route padding 739 cart
# route padding 740 cart
# route padding 741 cart
# route padding 742 cart
# route padding 743 cart
# route padding 744 cart
# route padding 745 cart
# route padding 746 cart
# route padding 747 cart
# route padding 748 cart
# route padding 749 cart
# route padding 750 cart
# route padding 751 cart
# route padding 752 cart
# route padding 753 cart
# route padding 754 cart
# route padding 755 cart
# route padding 756 cart
# route padding 757 cart
# route padding 758 cart
# route padding 759 cart
# route padding 760 cart
# route padding 761 cart
# route padding 762 cart
# route padding 763 cart
# route padding 764 cart
# route padding 765 cart
# route padding 766 cart
# route padding 767 cart
# route padding 768 cart
# route padding 769 cart
# route padding 770 cart
# route padding 771 cart
# route padding 772 cart
# route padding 773 cart
# route padding 774 cart
# route padding 775 cart
# route padding 776 cart
# route padding 777 cart
# route padding 778 cart
# route padding 779 cart
# route padding 780 cart
# route padding 781 cart
# route padding 782 cart
# route padding 783 cart
# route padding 784 cart
# route padding 785 cart
# route padding 786 cart
# route padding 787 cart
# route padding 788 cart
# route padding 789 cart
# route padding 790 cart
# route padding 791 cart
# route padding 792 cart
# route padding 793 cart
# route padding 794 cart
# route padding 795 cart
# route padding 796 cart
# route padding 797 cart
# route padding 798 cart
# route padding 799 cart
# route padding 800 cart
# route padding 801 cart
# route padding 802 cart
# route padding 803 cart
# route padding 804 cart
# route padding 805 cart
# route padding 806 cart
# route padding 807 cart
# route padding 808 cart
# route padding 809 cart
# route padding 810 cart
# route padding 811 cart
# route padding 812 cart
# route padding 813 cart
# route padding 814 cart
# route padding 815 cart
# route padding 816 cart
# route padding 817 cart
# route padding 818 cart
# route padding 819 cart
# route padding 820 cart
# route padding 821 cart
# route padding 822 cart
# route padding 823 cart
# route padding 824 cart
# route padding 825 cart
# route padding 826 cart
# route padding 827 cart
# route padding 828 cart
# route padding 829 cart
# route padding 830 cart
# route padding 831 cart
# route padding 832 cart
# route padding 833 cart
# route padding 834 cart
# route padding 835 cart
# route padding 836 cart
# route padding 837 cart
# route padding 838 cart
# route padding 839 cart
# route padding 840 cart
# route padding 841 cart
# route padding 842 cart
# route padding 843 cart
# route padding 844 cart
# route padding 845 cart
# route padding 846 cart
# route padding 847 cart
# route padding 848 cart
# route padding 849 cart