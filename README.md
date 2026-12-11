

# Constructive Results on the 1,2-Efficiency of Grid Graphs

Author: Ching Ho Chau

This repository contains a preprint of my manuscript resolving several conjectures and open problems from the paper [1,2-efficiency in grid graphs](https://doi.org/10.61091/um124-11) by Hedetniemi et al.
The abstract is as follows:

> In this note, we extend a previously established ring construction to square grid graphs of side length $4k+1$ and develop a two-column extension that establishes the 1,2-efficiency of all rectangular grid graphs with at least one even dimension. These results resolve Conjectures 7.2, 7.3 and 7.6, and also answer Problems 5.10 and 6.1 of Hedetniemi et al. (2025). We also disprove Conjecture 7.1 by establishing that $G_{32,32}$ has at least 32 non-isomorphic 1,2-efficient dominating sets. We finally discuss the use of simulated annealing in the discovery of these constructions and propose two further conjectures.


The paper is currently under revision after feedback from Utilitas Mathematica. 

## Computational Results
The complete source code used to obtain the computational results in the paper is avaliable. To reproduce, install the required dependency:

    pip install -r requirements.txt

Then run the enumeration:

    python enumeration.py

Minimum and maximum side lengths can be manually adjusted in the code.



Short bit about my own perspective for this paper:

The research initially began as trying to discover more ways to utilize simulated annealing and other hillclimbing-related techniques in ways more than just optimisation. One good use-case that I've discovered is the quick and plentiful generation of candidate constructions that satisfy certain constraints. The choice to research 1,2-efficiency grid graphs was motivated partly due to the mathematical accessibility of the topic, the ease of generating examples that satisfy the conjectures, and my general interest in graph theory.

I discovered all of the constructions in this paper through observing patterns in the examples generated through simulated annealing, and coming up with a general construction that explained successive examples. As such, I have to admit it does feel like the mathematical ideas were metaphorically handed to me on a "silver platter". The construction for the disproof of Conjecture 7.1 was especially genius, and even now I do not believe that it was something I can create on my own.

The proof stands independently from any computational verification, and I've tried my best to offer the most elegant and intutive way to prove 1,2-efficiency for the constructions. Although, I had to sacrifice some generality for the construction disproving Conjecture 7.1. I hope to present my full findings in another manuscript some day, but I don't think  they belong in this mathematical note which is more majorly concerned with resolving specific conjectures expositorily.


It is quite ironic how the majority of the paper is focused on proving conditions regarding the constructions, as I personally believe the experiences and algorithms used in finding said constructions are arguably more interesting and contain more content. Maybe I will write up the full methodology when I hopefully find more great uses for it.

With that said, it is entirely likely that there is some amazing mathematician with skills leagues beyond my ability that can characterise every possible 1,2-efficient dominating set for grid graphs of any arbitrary size. Nonetheless, this has been an enriching experience not least because I had the chance to do real research on unsolved mathematics and come up with a elegant solution that I find satisfying. 

Looking towards my future work, I believe hillclimbing-esque techniques can be useful not just for maximising score functions. The diversity and structure of the outputs can also be extremely useful, and assist in discovering new patterns or rules that can lead to new mathematical findings. 
