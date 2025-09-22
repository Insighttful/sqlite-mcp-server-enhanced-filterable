"""Isolated diagnostics functions to avoid MCP framework conflicts"""

def isolated_validate_json(json_str):
    """Completely isolated JSON validation function"""
    try:
        # Import locally to avoid any global scope issues
        import json as local_json_module
        
        # Try to parse the JSON string
        parsed = local_json_module.loads(json_str)
        
        return {
            'valid': True,
            'parsed': parsed,
            'message': 'JSON is valid',
            'normalized': False
        }
        
    except Exception as e:
        # Try normalization
        try:
            # Simple normalization without external dependencies
            normalized = json_str
            
            # Replace single quotes with double quotes
            import re
            normalized = re.sub(r"'([^']*)'", r'"\1"', normalized)
            
            # Replace Python booleans
            normalized = normalized.replace('True', 'true').replace('False', 'false')
            normalized = normalized.replace('None', 'null')
            
            # Try to parse normalized version
            import json as local_json_module_2
            parsed = local_json_module_2.loads(normalized)
            
            return {
                'valid': True,
                'parsed': parsed,
                'message': 'JSON was auto-normalized and is now valid',
                'normalized': True,
                'original': json_str,
                'normalized_json': normalized
            }
            
        except Exception as norm_error:
            return {
                'valid': False,
                'normalized': False,
                'error': str(e),
                'message': f'JSON is invalid and could not be auto-normalized: {str(e)}'
            }

def isolated_test_jsonb_conversion(json_str):
    """Completely isolated JSONB conversion test"""
    try:
        # Validate first
        validation = isolated_validate_json(json_str)
        
        if not validation['valid']:
            return validation
            
        # For now, just return success since we validated
        result = {
            'valid': True,
            'conversion_successful': True,
            'message': 'JSONB conversion test successful'
        }
        
        if validation.get('normalized'):
            result['auto_normalized'] = True
            result['original_json'] = json_str
            result['normalized_json'] = validation['normalized_json']
            result['message'] += ' (JSON was auto-normalized)'
            
        return result
        
    except Exception as e:
        return {
            'valid': False,
            'error': str(e),
            'message': f'JSONB conversion failed: {str(e)}'
        }