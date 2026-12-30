---
title: Thước làm trong bếp
form: 2
quote: "Trắng: có. Mịn: có. Thế là họ ghi vào giấy trắng mực đen rằng tôi là đường."
by: "Lọ muối, đơn phản đối"
---

Phía sau cửa hàng của ông Nagata có một gian bếp, và cả nhà chỉ có mỗi gian ấy là không ai đo cái gì. Ông nấu ăn bằng mũi. Oliver đã được trả lại chiếc thước học trò nên đến chào từ biệt. Cậu hỏi mì sợi ở đây dài bao nhiêu, và cả bếp im phăng phắc.

"Mấy hôm nay học gì, cứ lấy đồ trong bếp này mà làm lại được hết," cô bé Alice nói.

Thế là họ dọn bàn. Có giấy kẻ ô lấy ngoài cửa hàng, một hộp đường viên, một giá đầy lọ, và một dây đèn thừa ra từ một cung điện nào đó. Trang này kể lại những việc họ đã làm, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: ba chiếc thước và một hộp đường

Bạn cần một tờ giấy kẻ ô to và một hộp đường viên, không có đường thì dùng đậu khô. Đánh dấu một giao điểm của các đường kẻ làm lò bánh. Con quạ, người đưa thư và chiếc cần cẩu trong truyện đầu tiên lần lượt trải quả cầu của mình quanh đó. Mỗi bên đo bằng thước của mình, giao điểm nào cách lò bánh không quá $3$ ô thì đặt một viên đường.

- Người đưa thư đếm số ô dọc theo đường kẻ, cả đi ngang lẫn đi dọc.
- Cần cẩu lấy số lớn hơn trong hai số ấy.
- Con quạ đặt một dải giấy chéo qua tờ giấy. Với quạ, giao điểm sang $2$ và lên $2$ cách lò bánh $\sqrt8\approx2{,}83$ nên được một viên. Giao điểm sang $3$ và lên $1$ cách $\sqrt{10}\approx3{,}16$ nên không được viên nào.

Bạn đoán trước nhé: ai tốn nhiều đường nhất, và tốn hơn hai bên kia bao nhiêu?

| Cách không quá (ô) | Người đưa thư $d_1$ | Con quạ $d_2$ | Cần cẩu $d_\infty$ |
|---:|---:|---:|---:|
| 3 | 25 | 29 | 49 |
| 10 | 221 | 317 | 441 |

![Hình 1. Ba quả cầu bán kính 3 xếp bằng đường viên. Viên ở giữa là lò bánh. Mép liền nét là mép thuộc quả cầu, vì ở đây tính cả những nơi cách đúng 3.](figs/01-vi.svg)

Khoan dọn bàn. Giao điểm nào người đưa thư có đường thì con quạ cũng có, giao điểm nào con quạ có thì cần cẩu cũng có. Bây giờ cho người đưa thư đi xa tới $6$ ô. Lần này ông cần $85$ viên, và cả $49$ giao điểm của cần cẩu đều nằm trong số đó. Đấy chính là chuỗi $d_\infty\le d_2\le d_1\le2d_\infty$, viết bằng đường viên. Với bán kính $r$ nào, nhỏ đến đâu, cũng như vậy: quả cầu của cần cẩu có bán kính bằng một nửa thì nằm trong quả cầu của người đưa thư, quả cầu ấy nằm trong quả cầu của con quạ, rồi quả cầu của con quạ nằm trong quả cầu của cần cẩu. Vậy trong mỗi quả cầu của thước này đều có một quả cầu của từng thước kia, nên hỏi tập nào mở thì cả ba trả lời như nhau. (Những quả cầu bằng đường này tính cả mép, "không quá $r$", còn trong các truyện thì không, "gần hơn $r$". Với các tập mở thì chẳng khác gì, vì quả cầu không mép nằm trong quả cầu có mép, còn quả cầu có mép nằm trong mọi quả cầu không mép lớn hơn.)

### Thí nghiệm thứ hai: từ muối đến đường bao xa?

Bạn cần bốn thứ trong bếp và một cây bút chì. Trên giá của ông Nagata có muối, đường, bột mì và đậu lăng. Không thước dây nào nói được muối cách đường bao xa. Vậy hãy làm một chiếc thước theo kiểu Urysohn, tức là làm từ những bức tranh. Một câu hỏi được chấm điểm từ $0$ đến $1$ chính là một bức tranh như thế. Câu đầu tiên họ hỏi là "Có trắng không?", câu thứ hai là "Có mịn không?". Câu đầu có trọng số $\frac12$, câu sau $\frac14$.

Với hai câu ấy, muối và đường được điểm y như nhau, nên cách nhau $0$. Hai thứ khác nhau thì không được phép như vậy. Người đầu bếp nào từng cho nhầm cũng đồng ý. Thế là phải có câu thứ ba, trọng số $\frac18$: "Có ngọt không?"

| Câu hỏi | Trọng số | Muối | Đường | Bột mì | Đậu lăng |
|---|---:|---:|---:|---:|---:|
| Trắng? | 1/2 | 1 | 1 | 1 | 0 |
| Mịn? | 1/4 | 0,5 | 0,5 | 1 | 0 |
| Ngọt? | 1/8 | 0 | 1 | 0 | 0 |

Từ muối đến bột mì là $\frac12\cdot0+\frac14\cdot0{,}5+\frac18\cdot0=\frac18$, từ muối đến đường cũng $\frac18$. Còn đậu lăng thì ở tận ngoại ô.

![Hình 2. Gian bếp sau ba câu hỏi. Các con số trên đường nối là khoảng cách, bản đồ không vẽ theo tỉ lệ. Dưới mỗi tên là ba điểm số. Từ đường đến bột mì đi thẳng hay ghé qua muối cũng xa bằng nhau.](figs/02-vi.svg)

Đến lượt bạn: hãy đặt câu hỏi cho giá bếp nhà mình, đến khi không còn hai thứ nào cách nhau $0$. Rồi thử đổi thứ tự. Nếu câu "Có ngọt không?" được hỏi đầu tiên thì muối cách đường $\frac12$, không còn là $\frac18$. Thứ tự nào mới đúng? Còn tùy bạn định nấu món gì, và không thứ tự nào sai. Với bốn thứ thì thước nào làm kiểu ấy cũng cho một kết quả: tập nào cũng mở. Có vô hạn thứ thì phải xem kỹ hơn, và hai phép thử của ông Nagata dùng vào việc ấy.

### Thí nghiệm thứ ba: hai hành lang

Bạn cần một bộ bài tây. Hai hàng bài, hàng nọ dưới hàng kia, là hai hành lang của cung điện mà mỗi phòng có một ngọn đèn. Lá bài ngửa là đèn sáng, lá bài úp là đèn tắt. Hàng trên xếp tám lá: ngửa, úp, ngửa, ngửa, úp, úp, ngửa, úp. Hàng dưới cũng xếp tám lá y như thế. Hai hành lang đều kéo dài mãi, nên đặt thêm một lá "phần còn lại", thay cho mọi đèn sau đèn thứ tám. Lá này một mặt ghi "đúng", mặt kia ghi "sai", lúc đầu để mặt "đúng".

Một ngọn đèn ở hành lang dưới là *đúng* nếu giống ngọn đèn ngay phía trên, nếu khác thì là *sai*. Khoảng cách giữa hai hành lang là tổng trọng số của các đèn sai: đèn thứ nhất $\frac12$, đèn thứ hai $\frac14$, cứ thế mà giảm. *Hãy làm cho khoảng cách nhỏ hơn $\frac14$ mà số đèn đúng ít nhất có thể.* Bạn đoán trước xem phải có mấy đèn đúng. Mà liệu con số ấy có hữu hạn không?

::: {.play #two-corridors}
![Hình 3. Hành lang trên không bao giờ đổi. Ở hành lang dưới, đèn 1, 4 và 8 đúng, mọi đèn khác đều sai, kể cả những đèn sau đèn thứ tám. Khoảng cách là 111/256, còn lớn quá.](figs/03-vi.svg)

Trên giấy: hàng trên để nguyên. Ở hàng dưới, muốn lật lá nào thì lật, kể cả lá "phần còn lại", rồi cộng trọng số của các đèn sai. Nếu lá "phần còn lại" ghi "sai" thì mọi đèn sau đèn thứ tám đều sai, và gộp lại chúng nặng $\frac1{256}$, vừa bằng một mình đèn $8$.
:::

Các trường hợp là thế này:

| Đèn nào sai | Khoảng cách | Nhỏ hơn 1/4? |
|---|---|---|
| Chỉ đèn 1 | $\frac12$ | không |
| Chỉ đèn 2 | $\frac14$ | không, vừa bằng |
| Mọi đèn từ đèn 3 trở đi | $\frac18+\frac1{16}+\cdots=\frac14$ | không, vừa bằng |
| Mọi đèn từ đèn 3 trở đi, trừ đèn 8 đúng | $\frac14-\frac1{256}=\frac{63}{256}$ | có, với ba đèn đúng |
| Mọi đèn từ đèn 4 trở đi | $\frac18$ | có, cũng với ba đèn đúng |

Vậy hai đèn đầu phải đúng, và trong các đèn còn lại cần thêm một đèn nữa, đèn nào cũng được. Ba đèn là đủ. Vô hạn đèn khác có sai cũng không sao. Tất cả các đèn từ đèn thứ ba trở đi gộp lại nặng đúng bằng một mình đèn thứ hai. Cả bọn cùng sai thì vừa bằng $\frac14$, nên phải có một đèn đúng để tụt xuống dưới.

## Câu đố

Câu 1 và 2 cần truyện thứ nhất, câu 3 truyện thứ hai, câu 4 truyện thứ ba, câu 5 truyện thứ tư. Câu 6 cần truyện thứ năm, còn hai câu cuối đi qua cả chương.

1. Nhà thờ ở phía đông lò bánh $6$ ô và phía bắc $8$ ô. Với con quạ, người đưa thư và cần cẩu thì nhà thờ cách lò bánh bao xa? Hãy kể một nơi mà cả ba cùng nói một số.
2. Oliver đo khoảng cách giữa hai nhà trên phố bằng bình phương của hiệu hai số nhà: $d(x,y)=(x-y)^2$. Lời hứa nào của metric không được giữ?
3. Trên giá có tám thứ. Bạn chỉ được đặt câu hỏi "có hay không": có tính $1$, không tính $0$. Cần ít nhất mấy câu để không còn hai thứ nào cách nhau $0$? Khi ấy, với các trọng số $\frac12,\frac14,\frac18,\dots$, khoảng cách lớn nhất có thể là bao nhiêu?
4. Hai hành lang cách nhau đúng $\frac12$. Những đèn nào sai? Có hai lời giải.
5. Trên Phố Dài, với mỗi số nguyên $n$, đội $n$ phụ trách từ $n$ đến $n+2$, không kể hai đầu. Nhà $2{,}5$ nằm trong mấy vùng, nhà $2$ nằm trong mấy vùng? Nếu các vùng cũ là $(-n;\ n)$ thì ba sắc lệnh có được giữ không?
6. Tầng $n$ của một thư viện làm từ các quả cầu bán kính $\frac1n$. Trong một tập mở, quanh một cư dân còn trống $0{,}01$. Ông Nagata phải lên tầng nào để chắc chắn tìm được một tấm thảm phủ lên người ấy mà không ra khỏi tập mở?
7. Có thước vừa không? Hãy dùng hai câu hỏi trên nắp hộp. (a) Thành phố có $100$ nơi, mỗi nơi đứng riêng là một tập mở. (b) Đường thẳng chỉ có hai tập mở là tập rỗng và cả đường thẳng. (c) Cung điện có các phòng $1,2,3,\dots$, mỗi phòng có hai viên đá, mỗi viên đứng riêng là một tập mở.
8. Oliver ghi vào sổ bốn câu, và cả bốn đều sai. Với mỗi câu, hãy tìm một thành phố chứng tỏ câu ấy sai. (a) Thành phố nào có thước cũng có cơ sở đếm được. (b) Thành phố paracompact nào cũng có thước. (c) Thành phố nào có thước cũng compact. (d) Nếu trước mỗi cửa nhà đều có một chiếc thước vừa với khu quanh đó thì có một chiếc thước vừa với cả thành phố.

::: {.answers}
**Lời giải.**

1. Con quạ nói $\sqrt{36+64}=10$, người đưa thư nói $6+8=14$, cần cẩu nói $8$. Nơi nào nằm thẳng hướng đông, tây, nam hoặc bắc của lò bánh thì cả ba nói cùng một số.
2. Lời hứa về đường vòng. Từ $0$ đến $2$ là $4$, mà ghé qua $1$ thì chỉ mất $1+1=2$.
3. Hai câu hỏi chỉ cho bốn cặp câu trả lời khác nhau, nên phải có ba câu, và ba câu thì đủ cho $2\cdot2\cdot2=8$ thứ. Khoảng cách lớn nhất là $\frac12+\frac14+\frac18=\frac78$, giữa hai thứ có câu trả lời nào cũng khác nhau.
4. Hoặc chỉ đèn $1$ sai, hoặc đèn $1$ đúng và mọi đèn khác đều sai. Nếu đèn $1$ sai thì riêng đèn ấy đã nặng $\frac12$, không được thêm gì nữa. Nếu đèn $1$ đúng thì các đèn còn lại phải góp đủ mặt mới vừa chạm $\frac12$.
5. Nhà $2{,}5$ nằm trong $(1;\ 3)$ và $(2;\ 4)$, tức là hai vùng. Nhà $2$ chỉ nằm trong $(1;\ 3)$. Ba sắc lệnh đều được giữ: nhà nào cũng có vùng, chừa mỗi bên $0{,}5$ thì nhiều nhất ba vùng lấn vào, và vùng mới nào cũng nằm trong một vùng cũ $(-n;\ n)$ khi $n$ đủ lớn.
6. Cần $\frac2n<0{,}01$, vậy $n$ phải lớn hơn $200$. Tầng $201$ là tầng đầu tiên mà ta chắc chắn được.
7. (a) Có. Thành phố ấy chính quy, và một tầng với $100$ tấm thảm là đủ. Chiếc thước lúc nào cũng nói $1$ thì vừa. (b) Không. Ở đó một nơi đứng riêng không phải là tập đóng, nên đường thẳng với danh sách ấy không chính quy. (c) Có, theo cách làm cho cung điện: mỗi phòng một chiếc thước, cắt ở $1$, rồi lấy trọng số $\frac12,\frac14,\frac18,\dots$
8. (a) Thành phố Ẩn Sĩ. (b) Hai viên đá có chung mọi tập mở. (c) Phố Dài. (d) Con phố có hai nhà số $0$.
:::

## Sổ tay của cả chương

Mì đã chín từ lâu. Trong lúc ăn, Alice chép cả chương vào một trang.

| Truyện | Câu hỏi | Ghi lại điều gì | Cẩn thận |
|---|---|---|---|
| Chiếc hộp rỗng | Thước có vừa với thành phố không? | $d(x,y)$ giữ bốn lời hứa, cùng các quả cầu | Một thành phố có nhiều chiếc thước, hoặc không có chiếc nào |
| Những bức tranh | Làm thước từ tập mở được không? | $\sum2^{-n}\lvert f_n(x)-f_n(y)\rvert$ | Thành phố phải chính quy và có cơ sở đếm được |
| Cung điện | Vô hạn phòng, một chiếc thước? | $\sum2^{-n}\min(d_n,1)$ | Chỉ khi các phòng đánh số được |
| Các đội cứu hỏa | Làm sao để khỏi chen chúc? | Một phủ mịn hơn, hữu hạn địa phương | Có thước thì paracompact, chiều ngược lại thì chưa chắc |
| Các ẩn sĩ | Đúng khi nào thì có thước? | Chính quy, có cơ sở $\sigma$-hữu hạn địa phương | Mỗi cửa nhà một chiếc thước vẫn chưa đủ |

::: {.verse}
**Ghi bên đĩa mì**

| Đưa thư, cần cẩu, quạ bay,
| Ba hình khác hẳn, xưa nay một lời.
| Đèn đầu là nặng nhất rồi,
| Vài phòng đầu đúng, hai nơi gần kề.
| Tranh nhiều chớ để nặng nề,
| Chia tầng mà xếp, chẳng hề chen chân.
| Ai sang hỏi thước một lần,
| Hai câu trên nắp, trả dần từng câu.
:::

Ông Nagata đặt chiếc hộp lên giá. Hộp không còn rỗng, và cái nhãn cũng không còn hứa quá lời. Ông phủi bụi bên ngoài trước, rồi phủi cả bên trong. Mì ở đây dài bao nhiêu thì đến giờ vẫn chưa ai biết, vì đã hết mì.

## Cánh cửa tiếp theo

Sau ngôi nhà cuối cùng của Topolia có một con đường dẫn sang xứ khác. Tấm biển ghi *Vương quốc Hữu Tỉ*, vì số hữu tỉ là số viết được thành phân số. Ở đó mỗi nơi là một phân số, chẳng hạn $\frac75$ hay $\frac{141}{100}$, và ngoài các phân số ra thì không có nơi nào khác.

Oliver đang cầm chiếc thước và muốn dùng thử. Cậu đi từ $1$ đến $1{,}4$, rồi đến $1{,}41$, đến $1{,}414$, đến $1{,}4142$. Số nào cũng là phân số, nên bước nào chân cậu cũng chạm đất. Các bước dài $0{,}4$, rồi $0{,}01$, rồi $0{,}004$, rồi $0{,}0002$.

![Hình 4. Cuộc đi trong Vương quốc Hữu Tỉ. Mỗi đường là một đoạn ngắn của đường phía trên, phóng to mười lần. Vòng tròn đánh dấu một chỗ không có phân số nào. Bước đến 1,4142 quá ngắn nên không vẽ ở đây.](figs/04-vi.svg)

"Tớ sắp đến rồi!" cậu gọi.

Alice nhìn bản đồ. Bình phương của $1{,}414$ nhỏ hơn $2$ một chút, và cuộc đi đang hướng tới con số có bình phương đúng bằng $2$. Nhưng không phân số nào có bình phương như vậy. (Rút gọn phân số $\frac pq$ đến khi không rút được nữa. Nếu $p^2=2q^2$ thì $p$ chẵn, nên $p^2$ chia hết cho $4$, và thế là $q$ cũng chẵn. Vậy vẫn còn rút gọn được cho $2$.) Vương quốc không có nơi nào ở đó, chỉ có những phân số ở hai bên, muốn gần bao nhiêu cũng được. Chiếc thước của Oliver là thước tốt, lại vừa với vương quốc này. Chỉ có điều nó không biết là đang thiếu một thứ.

Nếu các bước mỗi lúc một gần nhau hơn mà lại không có nơi nào để đến thì sao?
