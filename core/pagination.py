from rest_framework.pagination import PageNumberPagination

class MemoryPagination(PageNumberPagination):
    
    page_size = 20
    
    page_size_query_param = ("page_Size")
    
    max_page_size = 100