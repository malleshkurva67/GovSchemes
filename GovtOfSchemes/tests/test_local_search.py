import sys
import os

# Append project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.local_search import search_schemes

def test_p_kisan():
    results = search_schemes("PM Kisan")
    print(f"\nResult for 'PM Kisan':")
    for r in results[:2]:
        print(f"  - {r['scheme_name']} (Score: {r['score']})")
    assert results[0]['scheme_name'] == 'PM Kisan Samman Nidhi', "PM Kisan should be top result"

def test_women():
    results = search_schemes("Women")
    print(f"\nResults for 'Women':")
    for r in results[:3]:
        print(f"  - {r['scheme_name']} (Score: {r['score']})")
    assert any("Women" in str(r['category']) for r in results), "Should find women category schemes"

def test_telangana_farmer():
    results = search_schemes("Telangana farmer")
    print(f"\nResults for 'Telangana farmer':")
    for r in results[:3]:
        print(f"  - {r['scheme_name']} (Score: {r['score']})")
    assert any("Rythu Bandhu" == r['scheme_name'] for r in results), "Should find Rythu Bandhu for Telangana farmer"

if __name__ == "__main__":
    try:
        test_p_kisan()
        test_women()
        test_telangana_farmer()
        print("\nAll core tests PASSED!")
    except Exception as e:
        print(f"\nTests FAILED: {e}")
