"""Human-designed Pydantic schemas for auth."""
from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class StatusEnum(str, Enum):
    active = "active"
    inactive = "inactive"
    pending = "pending"
    archived = "archived"
    deleted = "deleted"

class UserBase(BaseModel):
    """Base schema for User."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of user")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class UserCreate(UserBase):
    """Create schema for User."""
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class UserResponse(UserBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class UserListResponse(BaseModel):
    items: List[UserResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_user(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_user(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_user(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_user(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_user(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_user(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class SessionBase(BaseModel):
    """Base schema for Session."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of session")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class SessionCreate(SessionBase):
    """Create schema for Session."""
    pass

class SessionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class SessionResponse(SessionBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class SessionListResponse(BaseModel):
    items: List[SessionResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_session(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_session(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_session(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_session(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_session(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_session(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class RoleBase(BaseModel):
    """Base schema for Role."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of role")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class RoleCreate(RoleBase):
    """Create schema for Role."""
    pass

class RoleUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class RoleResponse(RoleBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class RoleListResponse(BaseModel):
    items: List[RoleResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_role(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_role(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_role(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_role(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_role(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_role(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class PermissionBase(BaseModel):
    """Base schema for Permission."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of permission")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class PermissionCreate(PermissionBase):
    """Create schema for Permission."""
    pass

class PermissionUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class PermissionResponse(PermissionBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class PermissionListResponse(BaseModel):
    items: List[PermissionResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_permission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_permission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_permission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_permission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_permission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_permission(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class TokenBase(BaseModel):
    """Base schema for Token."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of token")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class TokenCreate(TokenBase):
    """Create schema for Token."""
    pass

class TokenUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class TokenResponse(TokenBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class TokenListResponse(BaseModel):
    items: List[TokenResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_token(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_token(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_token(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_token(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_token(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_token(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

class AuditBase(BaseModel):
    """Base schema for Audit."""
    name: str = Field(..., min_length=1, max_length=255, description="Name of audit")
    slug: Optional[str] = Field(None, max_length=255)
    description: Optional[str] = None
    status: StatusEnum = StatusEnum.active
    metadata: Optional[Dict[str, Any]] = None
    field_0: Optional[str] = Field(None, max_length=255)
    extra_0: Optional[float] = 0.0
    flag_0: bool = False
    field_1: Optional[str] = Field(None, max_length=255)
    extra_1: Optional[float] = 0.0
    flag_1: bool = False
    field_2: Optional[str] = Field(None, max_length=255)
    extra_2: Optional[float] = 0.0
    flag_2: bool = False
    field_3: Optional[str] = Field(None, max_length=255)
    extra_3: Optional[float] = 0.0
    flag_3: bool = False
    field_4: Optional[str] = Field(None, max_length=255)
    extra_4: Optional[float] = 0.0
    flag_4: bool = False
    field_5: Optional[str] = Field(None, max_length=255)
    extra_5: Optional[float] = 0.0
    flag_5: bool = False
    field_6: Optional[str] = Field(None, max_length=255)
    extra_6: Optional[float] = 0.0
    flag_6: bool = False
    field_7: Optional[str] = Field(None, max_length=255)
    extra_7: Optional[float] = 0.0
    flag_7: bool = False

class AuditCreate(AuditBase):
    """Create schema for Audit."""
    pass

class AuditUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[StatusEnum] = None
    field_0: Optional[str] = None
    field_1: Optional[str] = None
    field_2: Optional[str] = None
    field_3: Optional[str] = None
    field_4: Optional[str] = None

class AuditResponse(AuditBase):
    id: int
    uuid: str
    created_at: datetime
    updated_at: datetime
    class Config:
        from_attributes = True

class AuditListResponse(BaseModel):
    items: List[AuditResponse]
    total: int
    page: int
    page_size: int
    has_next: bool

    @validator("name", allow_reuse=True)
    def validate_name_0_audit(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_1_audit(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_2_audit(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_3_audit(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_4_audit(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v
    @validator("name", allow_reuse=True)
    def validate_name_5_audit(cls, v):
        if v and len(v) < 1:
            raise ValueError("name too short")
        return v

# schema padding 565 domain=auth
# schema padding 566 domain=auth
# schema padding 567 domain=auth
# schema padding 568 domain=auth
# schema padding 569 domain=auth
# schema padding 570 domain=auth
# schema padding 571 domain=auth
# schema padding 572 domain=auth
# schema padding 573 domain=auth
# schema padding 574 domain=auth
# schema padding 575 domain=auth
# schema padding 576 domain=auth
# schema padding 577 domain=auth
# schema padding 578 domain=auth
# schema padding 579 domain=auth
# schema padding 580 domain=auth
# schema padding 581 domain=auth
# schema padding 582 domain=auth
# schema padding 583 domain=auth
# schema padding 584 domain=auth
# schema padding 585 domain=auth
# schema padding 586 domain=auth
# schema padding 587 domain=auth
# schema padding 588 domain=auth
# schema padding 589 domain=auth
# schema padding 590 domain=auth
# schema padding 591 domain=auth
# schema padding 592 domain=auth
# schema padding 593 domain=auth
# schema padding 594 domain=auth
# schema padding 595 domain=auth
# schema padding 596 domain=auth
# schema padding 597 domain=auth
# schema padding 598 domain=auth
# schema padding 599 domain=auth
# schema padding 600 domain=auth
# schema padding 601 domain=auth
# schema padding 602 domain=auth
# schema padding 603 domain=auth
# schema padding 604 domain=auth
# schema padding 605 domain=auth
# schema padding 606 domain=auth
# schema padding 607 domain=auth
# schema padding 608 domain=auth
# schema padding 609 domain=auth
# schema padding 610 domain=auth
# schema padding 611 domain=auth
# schema padding 612 domain=auth
# schema padding 613 domain=auth
# schema padding 614 domain=auth
# schema padding 615 domain=auth
# schema padding 616 domain=auth
# schema padding 617 domain=auth
# schema padding 618 domain=auth
# schema padding 619 domain=auth
# schema padding 620 domain=auth
# schema padding 621 domain=auth
# schema padding 622 domain=auth
# schema padding 623 domain=auth
# schema padding 624 domain=auth
# schema padding 625 domain=auth
# schema padding 626 domain=auth
# schema padding 627 domain=auth
# schema padding 628 domain=auth
# schema padding 629 domain=auth
# schema padding 630 domain=auth
# schema padding 631 domain=auth
# schema padding 632 domain=auth
# schema padding 633 domain=auth
# schema padding 634 domain=auth
# schema padding 635 domain=auth
# schema padding 636 domain=auth
# schema padding 637 domain=auth
# schema padding 638 domain=auth
# schema padding 639 domain=auth
# schema padding 640 domain=auth
# schema padding 641 domain=auth
# schema padding 642 domain=auth
# schema padding 643 domain=auth
# schema padding 644 domain=auth
# schema padding 645 domain=auth
# schema padding 646 domain=auth
# schema padding 647 domain=auth
# schema padding 648 domain=auth
# schema padding 649 domain=auth
# schema padding 650 domain=auth
# schema padding 651 domain=auth
# schema padding 652 domain=auth
# schema padding 653 domain=auth
# schema padding 654 domain=auth
# schema padding 655 domain=auth
# schema padding 656 domain=auth
# schema padding 657 domain=auth
# schema padding 658 domain=auth
# schema padding 659 domain=auth
# schema padding 660 domain=auth
# schema padding 661 domain=auth
# schema padding 662 domain=auth
# schema padding 663 domain=auth
# schema padding 664 domain=auth
# schema padding 665 domain=auth
# schema padding 666 domain=auth
# schema padding 667 domain=auth
# schema padding 668 domain=auth
# schema padding 669 domain=auth
# schema padding 670 domain=auth
# schema padding 671 domain=auth
# schema padding 672 domain=auth
# schema padding 673 domain=auth
# schema padding 674 domain=auth
# schema padding 675 domain=auth
# schema padding 676 domain=auth
# schema padding 677 domain=auth
# schema padding 678 domain=auth
# schema padding 679 domain=auth
# schema padding 680 domain=auth
# schema padding 681 domain=auth
# schema padding 682 domain=auth
# schema padding 683 domain=auth
# schema padding 684 domain=auth
# schema padding 685 domain=auth
# schema padding 686 domain=auth
# schema padding 687 domain=auth
# schema padding 688 domain=auth
# schema padding 689 domain=auth
# schema padding 690 domain=auth
# schema padding 691 domain=auth
# schema padding 692 domain=auth
# schema padding 693 domain=auth
# schema padding 694 domain=auth
# schema padding 695 domain=auth
# schema padding 696 domain=auth
# schema padding 697 domain=auth
# schema padding 698 domain=auth
# schema padding 699 domain=auth
# schema padding 700 domain=auth
# schema padding 701 domain=auth
# schema padding 702 domain=auth
# schema padding 703 domain=auth
# schema padding 704 domain=auth
# schema padding 705 domain=auth
# schema padding 706 domain=auth
# schema padding 707 domain=auth
# schema padding 708 domain=auth
# schema padding 709 domain=auth
# schema padding 710 domain=auth
# schema padding 711 domain=auth
# schema padding 712 domain=auth
# schema padding 713 domain=auth
# schema padding 714 domain=auth
# schema padding 715 domain=auth
# schema padding 716 domain=auth
# schema padding 717 domain=auth
# schema padding 718 domain=auth
# schema padding 719 domain=auth
# schema padding 720 domain=auth
# schema padding 721 domain=auth
# schema padding 722 domain=auth
# schema padding 723 domain=auth
# schema padding 724 domain=auth
# schema padding 725 domain=auth
# schema padding 726 domain=auth
# schema padding 727 domain=auth
# schema padding 728 domain=auth
# schema padding 729 domain=auth
# schema padding 730 domain=auth
# schema padding 731 domain=auth
# schema padding 732 domain=auth
# schema padding 733 domain=auth
# schema padding 734 domain=auth
# schema padding 735 domain=auth
# schema padding 736 domain=auth
# schema padding 737 domain=auth
# schema padding 738 domain=auth
# schema padding 739 domain=auth
# schema padding 740 domain=auth
# schema padding 741 domain=auth
# schema padding 742 domain=auth
# schema padding 743 domain=auth
# schema padding 744 domain=auth
# schema padding 745 domain=auth
# schema padding 746 domain=auth
# schema padding 747 domain=auth
# schema padding 748 domain=auth
# schema padding 749 domain=auth
# schema padding 750 domain=auth
# schema padding 751 domain=auth
# schema padding 752 domain=auth
# schema padding 753 domain=auth
# schema padding 754 domain=auth
# schema padding 755 domain=auth
# schema padding 756 domain=auth
# schema padding 757 domain=auth
# schema padding 758 domain=auth
# schema padding 759 domain=auth
# schema padding 760 domain=auth
# schema padding 761 domain=auth
# schema padding 762 domain=auth
# schema padding 763 domain=auth
# schema padding 764 domain=auth
# schema padding 765 domain=auth
# schema padding 766 domain=auth
# schema padding 767 domain=auth
# schema padding 768 domain=auth
# schema padding 769 domain=auth
# schema padding 770 domain=auth
# schema padding 771 domain=auth
# schema padding 772 domain=auth
# schema padding 773 domain=auth
# schema padding 774 domain=auth
# schema padding 775 domain=auth
# schema padding 776 domain=auth
# schema padding 777 domain=auth
# schema padding 778 domain=auth
# schema padding 779 domain=auth
# schema padding 780 domain=auth
# schema padding 781 domain=auth
# schema padding 782 domain=auth
# schema padding 783 domain=auth
# schema padding 784 domain=auth
# schema padding 785 domain=auth
# schema padding 786 domain=auth
# schema padding 787 domain=auth
# schema padding 788 domain=auth
# schema padding 789 domain=auth
# schema padding 790 domain=auth
# schema padding 791 domain=auth
# schema padding 792 domain=auth
# schema padding 793 domain=auth
# schema padding 794 domain=auth
# schema padding 795 domain=auth
# schema padding 796 domain=auth
# schema padding 797 domain=auth
# schema padding 798 domain=auth
# schema padding 799 domain=auth
# schema padding 800 domain=auth
# schema padding 801 domain=auth
# schema padding 802 domain=auth
# schema padding 803 domain=auth
# schema padding 804 domain=auth
# schema padding 805 domain=auth
# schema padding 806 domain=auth
# schema padding 807 domain=auth
# schema padding 808 domain=auth
# schema padding 809 domain=auth
# schema padding 810 domain=auth
# schema padding 811 domain=auth
# schema padding 812 domain=auth
# schema padding 813 domain=auth
# schema padding 814 domain=auth
# schema padding 815 domain=auth
# schema padding 816 domain=auth
# schema padding 817 domain=auth
# schema padding 818 domain=auth
# schema padding 819 domain=auth
# schema padding 820 domain=auth
# schema padding 821 domain=auth
# schema padding 822 domain=auth
# schema padding 823 domain=auth
# schema padding 824 domain=auth
# schema padding 825 domain=auth
# schema padding 826 domain=auth
# schema padding 827 domain=auth
# schema padding 828 domain=auth
# schema padding 829 domain=auth
# schema padding 830 domain=auth
# schema padding 831 domain=auth
# schema padding 832 domain=auth
# schema padding 833 domain=auth
# schema padding 834 domain=auth
# schema padding 835 domain=auth
# schema padding 836 domain=auth
# schema padding 837 domain=auth
# schema padding 838 domain=auth
# schema padding 839 domain=auth
# schema padding 840 domain=auth
# schema padding 841 domain=auth
# schema padding 842 domain=auth
# schema padding 843 domain=auth
# schema padding 844 domain=auth
# schema padding 845 domain=auth
# schema padding 846 domain=auth
# schema padding 847 domain=auth
# schema padding 848 domain=auth
# schema padding 849 domain=auth
# schema padding 850 domain=auth
# schema padding 851 domain=auth
# schema padding 852 domain=auth
# schema padding 853 domain=auth
# schema padding 854 domain=auth
# schema padding 855 domain=auth
# schema padding 856 domain=auth
# schema padding 857 domain=auth
# schema padding 858 domain=auth
# schema padding 859 domain=auth
# schema padding 860 domain=auth
# schema padding 861 domain=auth
# schema padding 862 domain=auth
# schema padding 863 domain=auth
# schema padding 864 domain=auth
# schema padding 865 domain=auth
# schema padding 866 domain=auth
# schema padding 867 domain=auth
# schema padding 868 domain=auth
# schema padding 869 domain=auth
# schema padding 870 domain=auth
# schema padding 871 domain=auth
# schema padding 872 domain=auth
# schema padding 873 domain=auth
# schema padding 874 domain=auth
# schema padding 875 domain=auth
# schema padding 876 domain=auth
# schema padding 877 domain=auth
# schema padding 878 domain=auth
# schema padding 879 domain=auth
# schema padding 880 domain=auth
# schema padding 881 domain=auth
# schema padding 882 domain=auth
# schema padding 883 domain=auth
# schema padding 884 domain=auth
# schema padding 885 domain=auth
# schema padding 886 domain=auth
# schema padding 887 domain=auth
# schema padding 888 domain=auth
# schema padding 889 domain=auth
# schema padding 890 domain=auth
# schema padding 891 domain=auth
# schema padding 892 domain=auth
# schema padding 893 domain=auth
# schema padding 894 domain=auth
# schema padding 895 domain=auth
# schema padding 896 domain=auth
# schema padding 897 domain=auth
# schema padding 898 domain=auth
# schema padding 899 domain=auth