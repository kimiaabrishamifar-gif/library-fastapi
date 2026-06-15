from pydantic import BaseModel
from typing import Optional

# ====================== Author ======================
class AuthorBase(BaseModel):
    full_name: str
    birth_year: Optional[int] = None

class AuthorCreate(AuthorBase):
    pass

class Author(AuthorBase):
    id: int
    
    class Config:
        from_attributes = True

# ====================== Category ======================
class CategoryBase(BaseModel):
    title: str

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int
    
    class Config:
        from_attributes = True

# ====================== Book ======================
class BookBase(BaseModel):
    title: str
    description: Optional[str] = None
    publish_year: Optional[int] = None
    pages: Optional[int] = None
    author_id: int
    category_id: int

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: int
    
    class Config:
        from_attributes = True