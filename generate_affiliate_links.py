# This Python script generates affiliate links with tracking codes

def generate_link(base_url, affiliate_id, product_id):
    return f'{base_url}?affiliate_id={affiliate_id}&product_id={product_id}'

# Example usage
if __name__ == '__main__':
    base_url = 'https://example.com/product'
    affiliate_id = '12345'
    product_id = '67890'
    link = generate_link(base_url, affiliate_id, product_id)
    print(f'Generated Affiliate Link: {link}')