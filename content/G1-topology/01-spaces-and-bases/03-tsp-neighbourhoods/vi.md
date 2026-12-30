---
title: Chuyến đi đến đâu cũng tới
form: 2
---

Tiệc sinh nhật của Henry bắt đầu lúc bốn giờ, và đến sáu giờ thì Oliver đã gõ cửa mười một nhà. Cả thị trấn có mười hai nhà, nên nhà tiếp theo chắc chắn phải đúng. Đúng thật. Henry đứng ở cửa, đầu đội vương miện giấy. Sau lưng ông, Alice đã ăn đến miếng bánh thứ hai, vì cô bé chỉ việc đi theo mùi bánh.

Oliver đặt tấm thiệp mời lên bàn. Trên thiệp ghi: *Nhà tôi nằm trong một lân cận của thư viện.* Cậu hiểu là Henry ở gần thư viện, nên đã bắt đầu từ đó, rồi cứ ôm gói quà đi vòng quanh. Henry có vẻ giận. Trước khi gửi ông đã đọc lại câu ấy hai lần, và chữ nào cũng đúng. Sao một câu nói về một nơi chốn lại có thể đúng mà chẳng dẫn ai đến đâu?

## Lân cận lớn nhất

Ở nhà mình, "lân cận" là chỗ nhỏ và ở gần. Ở Topolia không có "gần", nên chữ này phải mang nghĩa khác. Chữ này nói rằng quanh một điểm còn có khoảng: **một tập hợp nhà là lân cận của một ngôi nhà nếu trong tập ấy có một khu phố chứa ngôi nhà đó.** Tập ấy có thể lớn hơn khu phố. Lớn hơn bao nhiêu cũng được.

Mà danh sách khu phố của thị trấn này thì ngắn. Có khu rỗng, có khu $\{\text{thư viện},\text{tiệm bánh}\}$, và có cả thị trấn. Bưu điện từng viết thư xin một khu cho riêng mình, nhưng bức thư bị thất lạc.

| Tập hợp | Có là lân cận của thư viện không? | Vì sao |
|---|---|---|
| thư viện và tiệm bánh | có | chính tập này là một khu phố |
| thư viện, tiệm bánh và bưu điện | có | bên trong có khu phố của hai nhà kia |
| thư viện và bưu điện | không | không khu phố nào có thư viện mà nằm gọn trong đó |
| tiệm bánh và bưu điện | không | không có thư viện trong đó |
| cả thị trấn | có | theo luật thứ nhất, cả thị trấn là một khu phố |

Hàng thứ hai cho thấy lân cận không nhất thiết là một khu phố. Hàng cuối cho thấy tấm thiệp dở ở đâu. Cả thị trấn là một lân cận của thư viện, mà ai chẳng ở trong thị trấn. Henry đã báo cho khách biết rằng nhà ông ở đâu đó.

![Hình 1. Thị trấn mười hai nhà. Tập có mép liền màu cam là một lân cận của thư viện, vì khu phố nét đứt nằm trong đó. Tập ấy không phải là khu phố.](figs/01-vi.svg)

Ông có thể nói rõ hơn một chút. "Có lân cận của thư viện *không* chứa nhà tôi." Câu này sẽ giúp Oliver khỏi gõ hai cửa, vì thư viện và tiệm bánh thì lân cận nào cũng chứa. Nhưng chỉ được đến thế. Với chính nhà Henry, và với chín nhà còn lại, lân cận duy nhất là cả thị trấn. Không câu nào chỉ dùng khu phố mà phân biệt được mười ngôi nhà này với nhau. Nhắc đến cánh cửa màu xanh thì hẳn là có ích, nhưng trong danh sách không ghi cửa.

::: {.verse}
**Tấm thiệp mời**

| Khi là một khúc phố con,
| Khi là cả xứ, núi non, ruộng đồng.
| Thiệp mời viết đúng như không:
| Nhà trong lân cận, mà trông ngả nào?
| Muốn mau tới tiệc, hãy vào
| Hỏi xem khu nhỏ nhất rào nhà ai.
:::

## Hai con kiến và tấm thớt

Có hai con kiến tìm đến chỗ vụn bánh. Chúng đậu trên tấm thớt vuông kê dưới chiếc bánh. Tấm thớt tính cả mép, và nằm trên một mặt bàn mà ta cứ coi là rộng bao nhiêu cũng được. Ở đây, khu phố là tập hợp mà mỗi điểm đều có một miếng tròn nhỏ quanh mình nằm trọn trong tập.

Con kiến thứ nhất đậu giữa tấm thớt. Quanh con kiến ấy có một miếng tròn toàn là thớt, vậy tấm thớt là một lân cận của con kiến này. Con kiến thứ hai đậu đúng trên mép. Miếng tròn nào quanh con này, dù chỉ bằng hạt đường, cũng dính một phần mặt bàn. Tấm thớt có con kiến thứ hai ở trên, vậy mà không phải là lân cận của con kiến ấy.

![Hình 2. Tấm thớt là một lân cận của con kiến thứ nhất. Miếng tròn nào quanh con kiến thứ hai cũng có một phần mặt bàn. Tấm thớt vẽ bằng nét liền, vì mép thuộc về tấm thớt.](figs/02-vi.svg)

Những điểm nhận một tập hợp làm lân cận hợp thành phần trong của tập ấy, tức là các điểm có cả một khu phố nằm trong tập. Nếu tập ấy là lân cận của mọi điểm thuộc mình thì tập ấy mở. Lý do là luật thứ hai. Hãy cho mỗi điểm một khu phố riêng nằm trong tập. Gộp tất cả các khu ấy lại thì phủ kín cả tập, mà không khu nào thò ra ngoài, vậy tập ấy là hợp của các khu phố. Do đó **một tập là mở khi và chỉ khi tập ấy là lân cận của mọi điểm của mình.** Đó chính là câu về khoảng quanh mình ở cửa hàng hôm nọ, nhưng giờ thì dùng được cho mọi thị trấn chứ không riêng con đường.

Đi ngược lại cũng được. Ta có thể quên hết các khu phố, chỉ nói với mỗi điểm rằng những tập nào là lân cận của điểm ấy. Khi đó cần có bốn điều.

1. Cả thị trấn là lân cận của mọi điểm, và điểm nào cũng thuộc mọi lân cận của mình.
2. Tập nào lớn hơn một lân cận thì cũng là lân cận.
3. Phần chung của hai lân cận của một điểm lại là lân cận của điểm ấy. Muốn thấy điều này, cứ lấy giao hai khu phố nằm bên trong.
4. Trong mỗi lân cận của một điểm có một lân cận nữa của điểm ấy, là lân cận của mọi điểm thuộc mình. Đó là khu phố nằm bên trong.

Ai đưa cho ta các lân cận có bốn tính chất này thì cũng đã đưa cho ta đúng một danh sách khu phố, vì chỉ cần dò xem tập nào là lân cận của mọi điểm thuộc mình.

## Thế nào là đã đến nơi?

Ăn bánh xong, mọi người chơi một trò về đi bộ. Một **chuyến đi** ghé một điểm ở mỗi bước, bước 1, bước 2, bước 3, cứ thế mãi, không bao giờ dừng. Nhà toán học gọi đó là một **dãy**, viết là $x_1,x_2,x_3$, và cứ thế. Oliver giỏi trò này lắm. Cậu đã tập suốt cả buổi chiều.

Trên con đường mà ở mỗi số có một người, hãy xét chuyến đi $1,\frac12,\frac13,\frac14$, cứ thế mãi. Alice muốn nói chuyến đi này càng lúc càng gần $0$. Không có thước thì nói thế nào?

Oliver cho rằng một chuyến đi đến nơi mà nó kết thúc. Nhưng chuyến này không kết thúc, và không bước nào đứng ở số $0$. Vậy "đến nơi" không thể là một bước. Alice thử cách khác. "Mời bác chọn một khu phố quanh số $0$," cô bảo Henry, "hẹp đến mấy cũng được, rồi cháu sẽ nói một bước. Từ bước ấy trở đi, cháu không ra khỏi khu của bác nữa."

Henry chọn khu từ $-\frac1{100}$ đến $\frac1{100}$, không kể hai đầu. Alice đáp bước $101$, vì $\frac1{101}$ nằm trong khu, và mọi bước sau cũng vậy. Henry chọn khu hẹp hơn, cô nói một bước muộn hơn. Khu phố nào cô cũng có câu trả lời, và đến nơi nghĩa là như thế:

**Một chuyến đi hội tụ về một điểm nếu với mỗi lân cận của điểm ấy, kể từ một bước nào đó trở đi, chuyến đi luôn ở trong lân cận ấy.** Điểm đó gọi là một **giới hạn** của chuyến đi, và ta viết $x_n\to x$. Nói "mỗi lân cận" hay "mỗi khu phố chứa điểm ấy" thì cũng như nhau, vì trong mỗi lân cận đều có một khu phố như vậy.

Chữ "mỗi" ở đây làm được việc mà tấm thiệp mời bỏ sót. Nếu chỉ cần một lân cận thôi, chẳng hạn cả con đường, thì chuyến đi nào cũng ở trong đó ngay từ bước đầu.

Mấy chữ "kể từ một bước nào đó trở đi" cũng không bỏ được. Chuyến đi $1,\frac12,1,\frac13,1,\frac14$, cứ thế mãi, ghé vào mọi khu phố quanh $0$ hết lần này đến lần khác. Nhưng cứ cách một bước lại quay về số $1$, nên lần nào cũng lại đi ra. Chuyến đi này không hội tụ về đâu cả.

![Hình 3. Hai chuyến đi trên con đường. Các bước tính từ trái sang phải, các số tính từ dưới lên, dải màu nhạt là một khu phố quanh 0. Chuyến thứ nhất ở hẳn trong dải từ bước 6. Chuyến thứ hai cứ đi ra mãi.](figs/03-vi.svg)

Máy tính bỏ túi sống nhờ những lời hứa như vậy. Hỏi số nào có bình phương bằng $2$, máy đưa ra $1{,}4$, rồi $1{,}41$, rồi $1{,}414$, trả tiền cho bao nhiêu chữ số thì được bấy nhiêu. Không bước nào là chính số ấy, vì các chữ số của số ấy không bao giờ hết. Nhưng ai nói rõ mình cần chính xác đến đâu thì sẽ được chỉ cho một bước mà từ đó trở đi là đủ tốt.

## Người đến đâu cũng đúng giờ

Trên con đường, một chuyến đi có nhiều nhất một giới hạn. Hai người ở hai số khác nhau có hai khoảng quanh mình không chung ai cả, vì ta có thể cắt con đường ở một chỗ giữa họ. Không chuyến đi nào ở trong cả hai khoảng kể từ một bước nào đó được.

Nhưng lập luận này sống nhờ hai khoảng rời nhau, mà không phải thị trấn nào cũng có. Ở thị trấn của ông thổi kèn, các khu phố là $\varnothing$, $\{1\}$ và $\{0,1\}$. Cứ để Oliver đứng yên ở nhà $1$. Đó cũng là một chuyến đi, $1,1,1$, cứ thế mãi. Cậu hội tụ về $1$, tất nhiên. Và cậu hội tụ về cả $0$: khu phố duy nhất chứa nhà $0$ là cả thị trấn, mà cậu thì lúc nào chẳng ở trong đó. Không nhấc chân bước nào mà cậu đã sang đến nhà bên cạnh.

Rồi cậu đến con phố không có điểm cuối, với các nhà $1,2,3$, cứ thế mãi. Ở đó một khu phố chỉ bỏ hữu hạn nhà, nếu không thì rỗng. Cậu muốn thăm mỗi nhà một lần nên đi $1,2,3,4$, cứ thế mãi. Chuyến đi này đến đâu? Hãy lấy nhà số $5$, ngôi nhà cậu đã đi qua từ lâu, và một khu phố chứa nhà ấy. Khu này bỏ, chẳng hạn, các nhà số $2$, $3$ và $8$. Sau bước $8$, cả ba nhà đã ở sau lưng, và cậu không bao giờ ra khỏi khu ấy nữa. Với khu phố khác chứa nhà số $5$ cũng vậy, chỉ khác con số. Vậy chuyến đi hội tụ về nhà số $5$. Mà số $5$ nào có gì đặc biệt. **Chuyến đi hội tụ về mọi ngôi nhà trên phố.**

![Hình 4. Chuyến đi 1, 2, 3, cứ thế mãi. Khu phố chứa nhà số 5 này bỏ các nhà 2, 3 và 8. Từ bước 9, chuyến đi ở hẳn trong khu.](figs/04-vi.svg)

| Chuyến đi | Ở đâu | Hội tụ về |
|---|---|---|
| $1,\frac12,\frac13,\frac14$, cứ thế mãi | con đường | chỉ $0$ |
| $1,\frac12,1,\frac13,1,\frac14$, cứ thế mãi | con đường | không về đâu |
| $1,1,1,1$, cứ thế mãi | thị trấn của ông thổi kèn | $0$ và $1$ |
| $0,1,0,1$, cứ thế mãi | thị trấn của ông thổi kèn | chỉ $0$ |
| $1,2,3,4$, cứ thế mãi | con phố không có điểm cuối | mọi nhà |
| $1,2,1,3,1,4$, cứ thế mãi | con phố không có điểm cuối | chỉ nhà $1$ |
| chuyến đi bất kỳ | thị trấn có tô pô thô | mọi nhà |
| $1,2,3,3,3$, cứ thế mãi | thị trấn có tô pô rời rạc | ngôi nhà mà chuyến đi dừng lại |

Ở hàng cuối, mỗi nhà là một khu phố riêng. Ở trong $\{3\}$ kể từ một bước nào đó nghĩa là đứng yên tại nhà số $3$. Vậy trong một thị trấn rời rạc, chỉ những chuyến đi rốt cuộc đứng yên mới hội tụ. Thị trấn càng nhiều khu phố thì càng khó đến nơi.

## Nơi không chuyến đi nào tìm ra

Tập đóng là tập có phần ngoài mở. Nhờ các chuyến đi, giờ ta biết điều đó có ích gì: **nếu một chuyến đi luôn ở trong một tập đóng và hội tụ thì mọi giới hạn của chuyến đi đều thuộc tập ấy.** Thật vậy, giả sử có một giới hạn nằm ngoài. Phần ngoài là một khu phố chứa giới hạn này. Vậy kể từ một bước nào đó chuyến đi phải ở phần ngoài, mà thật ra chuyến đi chưa bao giờ ra đó.

Vì thế các số từ $0$ đến $1$, kể cả hai đầu, giữ được mọi chuyến đi của mình. Bỏ đầu $0$ đi thì mất chuyến $\frac12,\frac13,\frac14$, cứ thế mãi. Oliver nảy ra một ý để khỏi phải nhắc đến khu phố nữa. Một tập là đóng nếu không chuyến đi nào dẫn ra ngoài. Cậu thích câu ấy lắm, và trên con đường thì câu ấy đúng.

Không phải ở đâu cũng đúng. Hãy lấy lại con đường, mỗi số một người, nhưng kèm một danh sách khác. Hãy hình dung một cuốn sổ có dòng thứ nhất, dòng thứ hai, dòng thứ ba, cứ thế không bao giờ hết, mỗi dòng ghi một người. Bây giờ một khu phố hoặc là rỗng, hoặc chỉ bỏ ra những người ghi vừa trong một cuốn sổ. Ba luật đều đúng. Luật thứ ba cần đến việc chép hai cuốn sổ vào một cuốn, mà việc ấy làm được: chép một dòng của cuốn này, rồi một dòng của cuốn kia, cứ thế thay phiên nhau. Đây là **tô pô đối đếm được**.

Trong thị trấn này, ai đến được nơi? Giả sử một chuyến đi hội tụ về $x$. Hãy ghi vào sổ mọi người mà chuyến đi ghé thăm, trừ $x$ nếu có $x$. Những người không có trong sổ làm thành một khu phố chứa $x$. Kể từ một bước nào đó, chuyến đi phải ở trong khu này, mà ở đó người duy nhất từng được ghé thăm là $x$. Vậy chỉ những chuyến đi rốt cuộc đứng yên ở đích mới đến nơi.

Giờ hãy nhìn các số từ $0$ đến $1$, kể cả hai đầu. Không chuyến đi nào dẫn ra ngoài. Nhưng tập này không đóng. Georg Cantor đã chứng minh rằng những số ấy không cuốn sổ nào ghi hết được, nên phần ngoài không phải là khu phố. Bao đóng của tập này còn là cả con đường. Một khu yên tĩnh sẽ phải bỏ ra tất cả các số ấy, mà chẳng cuốn sổ nào đủ dài. Người ở số $7$ bị tập này làm ồn, vậy mà không chuyến đi nào trong tập đến được số $7$.

![Hình 5. Bên trái: một giới hạn nằm ngoài tập đóng sẽ có một khu phố mà chuyến đi không bước nào đặt chân đến. Bên phải: trong thị trấn của cuốn sổ, không chuyến đi nào dẫn từ tập đến số 7, nhưng 7 vẫn thuộc bao đóng.](figs/05-vi.svg)

Trên con đường thì các chuyến đi là đủ. Nếu một tập làm ồn số $0$, ta chọn một người của tập ở giữa $-1$ và $1$, rồi một người ở giữa $-\frac12$ và $\frac12$, rồi ở giữa $-\frac13$ và $\frac13$, và được một chuyến đi trong tập hội tụ về $0$. Đó là vì khu phố nào quanh $0$ cũng chứa một trong những khoảng ấy. Trong thị trấn của cuốn sổ, không có dãy khoảng nào làm được như vậy. Khu phố quá nhiều so với các bước $1,2,3$, và khu phố biết nhiều hơn các chuyến đi.

## Con đường đã đi

![Hình 6. Từ tấm thiệp mời đến nơi không chuyến đi nào tìm ra.](figs/06-vi.svg)

Sáng hôm sau có thư. Rất nhiều thư, vì nhà nào trên con phố không có điểm cuối cũng viết cho Oliver.

::: {.verse}
**Thư cảm ơn**

| Phố kia dài mãi không cùng,
| Mỗi nhà một lượt, ung dung đi hoài.
| Sáng sau thư đến thật dài,
| Nhà nào cũng viết: "Mấy ai quý người,
| Đến chơi rồi ở lại chơi,
| Chẳng hề cáo bận, chẳng rời chúng tôi."
:::

Henry quyết sang năm sẽ làm tốt hơn. Ông sẽ viết ra tất cả các khu phố chứa nhà mình, ai cầm đủ danh sách thì không thể lạc. Ông lấy một tờ giấy, và để tập dượt, ông nghĩ đến những người trên con đường trước đã. Quanh số $0$ có khu từ $-1$ đến $1$. Có khu từ $-\frac12$ đến $\frac12$. Có khu gồm đoạn từ $-1$ đến $1$ cùng với đoạn từ $5$ đến $6$. Đến tối, tờ giấy đã kín cả hai mặt mà ông vẫn chưa viết xong phần mở đầu. Làm sao đưa cho người khác một danh sách mà không ai viết xong được?

## Bí mật toán học

> **Lân cận:** $N\subseteq X$ là một lân cận của $x$ nếu có tập mở $U$ sao cho $x\in U\subseteq N$. Một tập là mở khi và chỉ khi tập ấy là lân cận của mọi điểm của mình.
>
> **Bốn tính chất:** mọi lân cận của $x$ đều chứa $x$, và $X$ là một lân cận của $x$. Tập lớn hơn một lân cận cũng là lân cận. Giao của hai lân cận cũng vậy. Trong mỗi $N$ có một lân cận $M$ của $x$ là lân cận của mọi điểm thuộc $M$. Các họ có bốn tính chất này đến từ đúng một tô pô.
>
> **Hội tụ:** $x_n\to x$ nếu với mỗi lân cận $N$ của $x$ có một $n_0$ sao cho $x_n\in N$ với mọi $n\geq n_0$.
>
> **Giới hạn:** một dãy có thể có nhiều giới hạn. Nếu hai điểm khác nhau bất kỳ có hai lân cận rời nhau thì mỗi dãy có nhiều nhất một giới hạn.
>
> **Tập đóng:** nếu $F$ đóng, $x_n\in F$ với mọi $n$ và $x_n\to x$ thì $x\in F$. Điều ngược lại sai với tô pô đối đếm được trên $\mathbb R$: ở đó $x_n\to x$ chỉ khi $x_n=x$ kể từ một $n$ nào đó, còn $[0,1]$ không đóng.

Con số nhỏ trong $x_n$ là số thứ tự của bước, còn $n_0$ là bước mà từ đó chuyến đi ở hẳn lại. Hai tập rời nhau nếu không có điểm chung. Ký hiệu $[0,1]$ chỉ các số từ $0$ đến $1$, kể cả hai đầu. Một tập ghi vừa trong một cuốn sổ gọi là tập đếm được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Lân cận | Tấm thiệp mời có cả thị trấn bên trong | Nói rằng "quanh điểm này còn có khoảng" |
| Tập mở | Tấm thớt bỏ mép, chỗ nào kiến đậu cũng được | Kiểm tra một tập theo từng điểm |
| Hội tụ | Bác chọn khu phố, cháu nói một bước | Đến nơi mà không bước nào đứng ở đó |
| Nhiều giới hạn | Nhà nào cũng gửi thư cảm ơn | Thấy rằng cần có hai khoảng rời nhau |
| Tập đóng giữ giới hạn | Không chuyến đi nào dẫn ra ngoài | Biết giới hạn vẫn còn tính chất đã có |
| Tô pô đối đếm được | Cuốn sổ không bao giờ đủ dài | Thấy rằng các chuyến đi không biết hết mọi chuyện |

## Thử nghĩ xem

1. Trên con đường, tập tất cả các phân số có là lân cận của $0$ không? Các số từ $0$ đến $1$, kể cả hai đầu, có là lân cận của $\frac12$ không? Của $1$ thì sao?
2. Trên con phố không có điểm cuối, một chuyến đi qua các nhà $2,4,6,8$, cứ thế mãi. Chuyến ấy hội tụ về những nhà nào? Còn chuyến $1,2,3,1,2,3$, cứ thế mãi?
3. Ở thị trấn của ông thổi kèn, chuyến đi $1,1,1$, cứ thế mãi, hội tụ về $0$, nhưng $0,0,0$, cứ thế mãi, lại không hội tụ về $1$. Đó là do khu phố nào?

::: {.answers}
**Lời giải.** 1. Không, vì khoảng nào quanh $0$ cũng có những số không phải phân số. Với $\frac12$ thì có, chẳng hạn nhờ khoảng từ $\frac14$ đến $\frac34$. Với $1$ thì không, vì khoảng nào quanh $1$ cũng có số lớn hơn $1$. 2. Chuyến $2,4,6,8$ hội tụ về mọi nhà, kể cả các nhà số lẻ: mỗi khu phố chỉ bỏ hữu hạn nhà, và qua hết những nhà ấy thì chuyến đi ở hẳn trong khu. Chuyến $1,2,3,1,2,3$ không hội tụ về đâu. Nhà $x$ nào cũng có một khu phố vắng nhà $1$ hoặc một khu phố vắng nhà $2$, và chuyến đi cứ ra khỏi khu ấy mãi. 3. Do khu $\{1\}$. Khu này chứa nhà $1$, mà chuyến $0,0,0$ không bao giờ ở đó. Còn quanh nhà $0$ thì không có khu phố nào vắng nhà $1$.
:::

## Ghi chú lịch sử

**Nhà toán học viết hài kịch.** Felix Hausdorff muốn trở thành nhà soạn nhạc, nhưng bị cha mẹ thuyết phục bỏ ý định ấy. Ông trở thành nhà toán học, song bạn bè ông hầu hết là nhà văn và nghệ sĩ, và ông in sách triết học cùng thơ dưới cái tên Paul Mongré. Năm 1904 ông cho in một vở hài kịch, và năm 1912 vở ấy được đem lên sân khấu, rất thành công. Hai năm sau, năm 1914, ông xuất bản một cuốn sách về tập hợp. Trong đó ông định nghĩa lân cận bằng bốn tiên đề, không một lời nhắc đến khoảng cách. Chính một lân cận kiểu ấy đã được Henry viết lên tấm thiệp mời.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Felix Hausdorff" và "A history of Topology", MacTutor.*
