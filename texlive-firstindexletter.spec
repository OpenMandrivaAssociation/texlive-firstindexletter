%global tl_name firstindexletter
%global tl_revision 79458

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Enlarged initials for the first entries of index letter groups
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/firstindexletter
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/firstindexletter.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/firstindexletter.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This LaTeX package helps to visually emphasize the first item of each
index letter group by enlarging its initial letter. The package is
intended primarily for indexes generated with xindy/texindy. It works at
LaTeX macro level: instead of modifying the generated .ind file, it
hooks into the index environment and formats the first entry of each
effective letter group. The package provides configurable initial size,
font family and color, and includes simple optical kerning adjustments
for selected initial-letter pairs. It also supports Hungarian multi-
character initials such as Cs, Gy, Ly, Ny, Sz, Ty and Zs, with
configurable handling of Dz and Dzs. The distribution includes the
package file, documentation, examples, and a Hungarian manual.

