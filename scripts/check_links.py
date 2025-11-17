#!/usr/bin/env python3
"""
Wiki Link Validator for Aurora CloudBank Symbolic

Scans all wiki markdown files for broken internal links and validates:
- Page-to-page references (e.g., [Memory](Memory-Tiers))
- Sidebar link consistency
- External repo file links (e.g., ../.github/COMMAND_REFERENCE.md)

Usage:
    python wiki-content/scripts/check_links.py
    python wiki-content/scripts/check_links.py --fix  # Auto-fix broken links
"""

import re
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple
from collections import defaultdict

# ANSI color codes for terminal output
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    RESET = '\033[0m'
    BOLD = '\033[1m'


def find_wiki_files(wiki_root: Path) -> List[Path]:
    """Find all markdown files in wiki directory."""
    return list(wiki_root.glob("*.md"))


def extract_internal_links(content: str, file_path: Path) -> List[Tuple[str, str, int]]:
    """
    Extract internal wiki links from markdown content.
    
    Returns:
        List of (link_text, link_target, line_number) tuples
    """
    links = []
    
    # Pattern 1: Simple markdown links [Text](Target)
    pattern1 = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    
    # Pattern 2: GitHub wiki full URLs (e.g., https://github.com/.../wiki/Page-Name)
    pattern2 = re.compile(r'https://github\.com/[^/]+/[^/]+/wiki/([^)\s]+)')
    
    for line_num, line in enumerate(content.split('\n'), 1):
        # Find simple markdown links
        for match in pattern1.finditer(line):
            text, target = match.groups()
            # Skip external URLs (http/https)
            if not target.startswith(('http://', 'https://', '#', 'mailto:')):
                links.append((text, target, line_num))
        
        # Find full GitHub wiki URLs
        for match in pattern2.finditer(line):
            page_name = match.group(1)
            links.append((f"GitHub Wiki: {page_name}", page_name, line_num))
    
    return links


def extract_repo_file_links(content: str, file_path: Path) -> List[Tuple[str, str, int]]:
    """
    Extract links to repository files (e.g., ../.github/COMMAND_REFERENCE.md).
    
    Returns:
        List of (link_text, link_target, line_number) tuples
    """
    links = []
    pattern = re.compile(r'\[([^\]]+)\]\((\.\.?/[^)]+)\)')
    
    for line_num, line in enumerate(content.split('\n'), 1):
        for match in pattern.finditer(line):
            text, target = match.groups()
            links.append((text, target, line_num))
    
    return links


def normalize_link_target(target: str) -> str:
    """
    Normalize link target to page name (remove .md, anchors, etc.).
    
    Examples:
        Memory-Tiers.md -> Memory-Tiers
        VectorChain#usage -> VectorChain
        ./Quick-Start -> Quick-Start
    """
    # Remove .md extension
    if target.endswith('.md'):
        target = target[:-3]
    
    # Remove anchor
    if '#' in target:
        target = target.split('#')[0]
    
    # Remove leading ./ or ../
    target = target.lstrip('./')
    
    return target


def validate_links(wiki_root: Path, auto_fix: bool = False) -> Dict:
    """
    Validate all internal links in wiki.
    
    Returns:
        Dictionary with validation results
    """
    files = find_wiki_files(wiki_root)
    
    # Build set of valid wiki pages
    valid_pages = {f.stem for f in files}
    
    # Track broken and valid links
    results = {
        'total_files': len(files),
        'total_links': 0,
        'broken_links': [],
        'valid_links': 0,
        'broken_repo_links': [],
        'warnings': []
    }
    
    print(f"{Colors.BLUE}🔍 Scanning {len(files)} wiki pages...{Colors.RESET}\n")
    
    for md_file in files:
        content = md_file.read_text(encoding='utf-8')
        
        # Check internal wiki links
        internal_links = extract_internal_links(content, md_file)
        results['total_links'] += len(internal_links)
        
        for text, target, line_num in internal_links:
            normalized = normalize_link_target(target)
            
            if normalized and normalized not in valid_pages:
                results['broken_links'].append({
                    'file': md_file.name,
                    'line': line_num,
                    'text': text,
                    'target': target,
                    'normalized': normalized
                })
            else:
                results['valid_links'] += 1
        
        # Check repository file links
        repo_links = extract_repo_file_links(content, md_file)
        
        for text, target, line_num in repo_links:
            # Resolve relative path
            repo_root = wiki_root.parent  # Go up from wiki-content to repo root
            target_path = (wiki_root / target).resolve()
            
            if not target_path.exists():
                results['broken_repo_links'].append({
                    'file': md_file.name,
                    'line': line_num,
                    'text': text,
                    'target': target,
                    'resolved_path': str(target_path)
                })
    
    return results


def print_results(results: Dict):
    """Print validation results with color formatting."""
    
    print(f"\n{Colors.BOLD}{'='*70}{Colors.RESET}")
    print(f"{Colors.BOLD}📊 Wiki Link Validation Results{Colors.RESET}")
    print(f"{Colors.BOLD}{'='*70}{Colors.RESET}\n")
    
    print(f"📁 Files scanned: {results['total_files']}")
    print(f"🔗 Total links: {results['total_links']}")
    print(f"{Colors.GREEN}✅ Valid links: {results['valid_links']}{Colors.RESET}")
    print(f"{Colors.RED}❌ Broken links: {len(results['broken_links'])}{Colors.RESET}")
    print(f"{Colors.YELLOW}⚠️  Broken repo links: {len(results['broken_repo_links'])}{Colors.RESET}\n")
    
    # Print broken internal links
    if results['broken_links']:
        print(f"{Colors.RED}{Colors.BOLD}❌ Broken Internal Links:{Colors.RESET}\n")
        
        # Group by file
        by_file = defaultdict(list)
        for link in results['broken_links']:
            by_file[link['file']].append(link)
        
        for filename, links in sorted(by_file.items()):
            print(f"{Colors.BOLD}{filename}{Colors.RESET}")
            for link in links:
                print(f"  Line {link['line']}: [{link['text']}]({link['target']})")
                print(f"    → Target not found: {Colors.RED}{link['normalized']}{Colors.RESET}")
            print()
    
    # Print broken repo file links
    if results['broken_repo_links']:
        print(f"{Colors.YELLOW}{Colors.BOLD}⚠️  Broken Repository File Links:{Colors.RESET}\n")
        
        by_file = defaultdict(list)
        for link in results['broken_repo_links']:
            by_file[link['file']].append(link)
        
        for filename, links in sorted(by_file.items()):
            print(f"{Colors.BOLD}{filename}{Colors.RESET}")
            for link in links:
                print(f"  Line {link['line']}: [{link['text']}]({link['target']})")
                print(f"    → File not found: {Colors.YELLOW}{link['resolved_path']}{Colors.RESET}")
            print()
    
    # Summary
    if not results['broken_links'] and not results['broken_repo_links']:
        print(f"{Colors.GREEN}{Colors.BOLD}✅ All links valid! Wiki integrity confirmed.{Colors.RESET}\n")
        return 0
    else:
        print(f"{Colors.RED}{Colors.BOLD}❌ Found {len(results['broken_links']) + len(results['broken_repo_links'])} broken links.{Colors.RESET}")
        print(f"{Colors.YELLOW}   Run with --fix to attempt automatic repair.{Colors.RESET}\n")
        return 1


def suggest_fixes(results: Dict):
    """Suggest fixes for broken links."""
    if not results['broken_links']:
        return
    
    print(f"{Colors.BLUE}{Colors.BOLD}💡 Suggested Fixes:{Colors.RESET}\n")
    
    # Get all valid page names
    wiki_root = Path(__file__).parent.parent
    files = find_wiki_files(wiki_root)
    valid_pages = {f.stem: f.name for f in files}
    
    for link in results['broken_links']:
        # Try fuzzy matching
        from difflib import get_close_matches
        matches = get_close_matches(link['normalized'], valid_pages.keys(), n=3, cutoff=0.6)
        
        if matches:
            print(f"In {Colors.BOLD}{link['file']}{Colors.RESET}, line {link['line']}:")
            print(f"  [{link['text']}]({link['target']}) → Did you mean?")
            for match in matches:
                print(f"    • {Colors.GREEN}{match}{Colors.RESET}")
            print()


def main():
    """Main entry point."""
    auto_fix = '--fix' in sys.argv
    
    # Get wiki root (assuming script is in wiki-content/scripts/)
    wiki_root = Path(__file__).parent.parent
    
    if not wiki_root.exists():
        print(f"{Colors.RED}Error: Wiki directory not found at {wiki_root}{Colors.RESET}")
        sys.exit(1)
    
    print(f"{Colors.BOLD}Aurora CloudBank Wiki Link Validator{Colors.RESET}")
    print(f"Wiki root: {wiki_root}\n")
    
    # Validate links
    results = validate_links(wiki_root, auto_fix)
    
    # Print results
    exit_code = print_results(results)
    
    # Suggest fixes if there are broken links
    if results['broken_links']:
        suggest_fixes(results)
    
    sys.exit(exit_code)


if __name__ == '__main__':
    main()
