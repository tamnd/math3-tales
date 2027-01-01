---
title: Con cừu đứng cao nhất
form: 2
quote: "Tôi từng là con cừu đứng cao nhất những ba lần. Lần nào cũng chỉ đến khi tôi ngoảnh nhìn lên dốc."
by: "Một con cừu không có chuông"
---

Chưa đến trưa mà quả chuông vàng đã lần lượt đeo trên năm cái cổ khác nhau, và con cừu thứ sáu đang hắng giọng. Quả chuông là phần thưởng dưới làng gửi lên, kèm một tấm thiếp ghi thể lệ gồm hai câu: "Hãy tìm chỗ cao nhất trên đồng cỏ. Con cừu nào đứng ở đó thì được quả chuông." Bác chăn cừu đã hứa sẽ trao xong trước bữa xúp.

Đồng cỏ tròn, cọc giữa ở $(0;\ 0)$, hàng rào cách cọc giữa $100$ bước, và mặt đất không bằng phẳng. Đất dốc lên về phía đông bắc, nơi con dê có cây cọc của nó trên hàng rào, ở $(60;\ 80)$. Tại chỗ cách cọc giữa $x$ bước về phía đông và $y$ bước về phía bắc, mặt đất có độ cao

$$h(x,y)=\frac{0{,}6x+0{,}8y}{10}$$

Vậy cọc giữa đứng ở độ cao $0$, còn những chỗ thấp hơn nó thì mang dấu trừ. Bác chăn cừu đi lên dốc về phía con dê, hết con cừu này đến con cừu khác.

| Cừu số | Chỗ đứng | Độ cao |
|---:|---|---:|
| 1 | $(30;\ 40)$ | 5 |
| 2 | $(40;\ 53{,}3)$ | 6,67 |
| 3 | $(45;\ 60)$ | 7,5 |
| 4 | $(48;\ 64)$ | 8 |
| 9 | $(54;\ 72)$ | 9 |
| 17 | $(56{,}7;\ 75{,}6)$ | 9,44 |

Lần nào cũng vậy, bác vừa buộc xong quả chuông thì từ phía trên lại có tiếng be be. Con cừu số $k$ đứng ở độ cao $10-\frac{10}{k+1}$. Con số $17$ là con cuối cùng, và nó đứng cao hơn mọi con khác. Nhưng thể lệ hỏi chỗ cao nhất, mà phía trên nó vẫn còn cỏ. Đàn cừu có đông hơn nữa thì mỗi con thêm vào lại đứng cao hơn con trước một chút, nhưng không con nào lên tới $10$. Ấy là vì theo lệ cũ, đồng cỏ tính không kể hàng rào.

![Hình 1. Nhát cắt dọc phần trên của đồng cỏ, lên đến cây cọc của con dê. Không kể hàng rào thì phía trên con cừu nào cũng còn chỗ cho một con nữa.](figs/01-vi.svg)

## Hàng rào quyết định

Vậy là không có chỗ nào cao nhất ư? Trong đồng cỏ này thì không có. Theo truyện 2.1, quanh chỗ nào cũng có một vòng tròn nằm lọt trong đồng cỏ, nên từ chỗ nào cũng còn bước lên dốc được một bước nhỏ.

Bác chăn cừu nghĩ đến đôi chân của mình. "Từ hôm nay, hàng rào thuộc về đồng cỏ," bác nói. Thế là tìm một loáng là xong. Không ai trong đồng cỏ đứng cao hơn một phần mười khoảng cách từ mình đến cọc giữa. Đó là vì $0{,}6x+0{,}8y$ là tích vô hướng của $(x;\ y)$ với vector $(0{,}6;\ 0{,}8)$ có độ dài $1$, và theo Chương 1, một tích như thế không bao giờ vượt quá độ dài của $(x;\ y)$. Khoảng cách nhiều nhất là $100$, nên độ cao nhiều nhất là $10$. Và tại $(60;\ 80)$, độ cao bằng $\frac{36+64}{10}=10$.

Ngồi trên cây cọc ấy là con dê. Nó ngồi đó từ bữa sáng.

Giả sử $f$ là một hàm số trên tập hợp $K$, và $q$ là một điểm của $K$ sao cho $f(x)\le f(q)$ với mọi $x$ trong $K$. Khi đó $f(q)$ gọi là **giá trị lớn nhất** của $f$ trên $K$. Với giá trị nhỏ nhất thì đổi chiều bất đẳng thức. Giá trị lớn nhất phải đạt được tại một điểm nào đó. Một con số mà các độ cao chỉ lại gần, như đàn cừu lại gần số $10$, thì không phải là giá trị lớn nhất.

![Hình 2. Đồng cỏ tròn nhìn từ trên xuống, có các đường mức. Kể cả hàng rào thì chỗ cao nhất là cây cọc của con dê, chỗ thấp nhất nằm ở phía đối diện.](figs/02-vi.svg)

::: {.verse}
**Quả chuông vàng**

| Cừu đầu đeo quả chuông vàng,
| Vừa nghiêng cổ ngắm, đã sang cừu nhì.
| Cừu nhì mới dợm bước đi,
| Cừu ba trên dốc thầm thì: "Cho tôi!"
| Chuông leo từng cổ lên đồi,
| Cổ nào cũng ấm một hồi lại không.
| Bác chăn ngước mắt mà trông:
| Trên rào ai đó thong dong gãi đầu.
| Dê ta ở đấy từ lâu,
| Chẳng thi, chẳng hỏi một câu, chỉ ngồi.
:::

## Ba đồng cỏ không có chỗ cao nhất

Oliver muốn biết có phải cứ có hàng rào là đủ hay không. "Mình thử phá cuộc thi xem sao," Alice nói. Hai bạn loay hoay một tiếng đồng hồ và tìm được ba cách.

| Đồng cỏ | Hỏng ở đâu | Các độ cao | Chỗ cao nhất |
|---|---|---|---|
| Sườn dốc không kể hàng rào | Không đóng | Lại gần số 10 | Không có |
| Một dải đất bắt đầu từ $x=0$ và kéo dài vô tận về phía đông, độ cao $\frac{x}{1+x}$ | Không bị chặn | 1/2, 2/3, 3/4, 4/5, ... | Không có, vì luôn dưới 1 |
| Một quả đồi tròn kể cả hàng rào, độ cao bằng 10 trừ một phần mười khoảng cách, đúng ở đỉnh có cái hố sâu 10 | Độ cao nhảy bậc | Lại gần số 10 | Không có, vì thiếu đỉnh |
| Sườn dốc kể cả hàng rào | Không hỏng gì | Từ -10 đến 10 | Cây cọc của con dê |

![Hình 3. Ba cách đánh mất chỗ cao nhất: thiếu hàng rào, dải đất dài vô tận, và cái hố đúng ở đỉnh.](figs/03-vi.svg)

Ở đồng cỏ thứ nhất, có một dãy cừu đi lọt qua chỗ thiếu hàng rào. Ở đồng cỏ thứ hai, chúng đi biệt về phía đông. Một tập hợp không để xảy ra chuyện ấy được gọi là tập **compact** trong truyện 2.3: mọi dãy trong tập hợp đều có một dãy con với giới hạn thuộc tập hợp. Trong $\mathbb R^n$, các tập compact chính là các tập đóng và bị chặn. Đồng cỏ thứ ba compact, nhưng độ cao của nó không **liên tục**. Ở gần đỉnh, độ cao xấp xỉ $10$, còn ở đỉnh thì độ cao bằng $0$.

Nếu không mắc lỗi nào trong ba lỗi ấy thì bao giờ cũng có chỗ cao nhất. Một hàm số liên tục trên một tập compact khác rỗng có giá trị lớn nhất và giá trị nhỏ nhất. Đó là **định lý giá trị lớn nhất, nhỏ nhất**, còn gọi là định lý Weierstrass.

## Vì sao phải có chỗ cao nhất

Lý do là cảnh chen chúc của truyện 2.3. Lấy $K$ là một đồng cỏ compact với độ cao $f$ liên tục.

Trước hết, các độ cao có thể vượt qua mọi con số không? Nếu có, thì trong $K$ có một chỗ cao hơn $1$, một chỗ cao hơn $2$, một chỗ cao hơn $3$, và cứ như vậy. Đặt ở mỗi chỗ một con cừu. Theo truyện 2.3, có một phần vô tận của đàn cừu này dồn về một chỗ $q$ trong $K$. Vì mặt đất liên tục, độ cao của những con cừu ấy tiến đến độ cao của $q$, mà đó là một con số cố định. Nhưng chúng lại vượt qua mọi con số. Hai điều không thể cùng đúng, vậy phải có một mức trần, tức là một **cận trên**.

Mức trần thì có nhiều. Nếu $12$ là một mức trần thì $13$ cũng vậy. Gọi $M$ là mức trần thấp nhất, tên trong toán học là **cận trên đúng** (supremum). Có mức thấp nhất ấy là vì trên trục số không có khe hở nào giữa các độ cao và các mức trần. Đó là tính đầy đủ của các số, đã kể ở tập N1. Không ai đứng cao hơn $M$. Vậy có ai đứng đúng ở $M$ không?

Số $M-\frac1k$ nhỏ hơn $M$, nên nó không phải là mức trần. Do đó với mỗi $k$ có một điểm $x_k$ trong $K$ sao cho

$$M-\frac1k<f(x_k)\le M$$

Lại đặt ở mỗi chỗ một con cừu, và lại có một phần đàn cừu dồn về một chỗ $q$ trong $K$. Độ cao của chúng tiến đến $M$, vì bị kẹp giữa $M-\frac1k$ và $M$. Độ cao của chúng cũng tiến đến $f(q)$, vì mặt đất liên tục. Vậy $f(q)=M$, và $q$ là chỗ cao nhất. Với chỗ thấp nhất thì nói lại y như thế, chỉ lật ngược mặt đất.

![Hình 4. Mỗi con cừu đứng trong một dải mỏng hơn dưới mức trần M. Một phần đàn cừu dồn về một chỗ q của đồng cỏ, và độ cao của q là M.](figs/04-vi.svg)

Nhờ $K$ compact mà ta có điểm $q$ nằm trong $K$, và nhờ $f$ liên tục mà ta biết độ cao của $q$. Còn $q$ ở đâu thì chứng minh này không nói. Cũng có thể có nhiều chỗ cùng cao nhất, và trên một đồng cỏ bằng phẳng thì chỗ nào cũng vậy. Chương 7 sẽ chỉ cách tìm những chỗ ấy.

Dù vậy, định lý vẫn rất có ích. Ở Chương 1, chuẩn $\lVert T\rVert$ của một ánh xạ tuyến tính là độ giãn lớn nhất của nó đối với các vector độ dài $1$. Đầu mút của các vector ấy lập thành một đường tròn, là tập đóng và bị chặn, còn độ dài sau khi giãn là một hàm liên tục. Vậy có một vector đạt độ giãn lớn nhất. Với tấm vải có $T(x,y)=(x+y,\ y)$, độ giãn này khoảng $1{,}618$.

![Hình 5. Các vector độ dài 1 và ảnh của chúng khi kéo tấm vải. Theo định lý, có một vector đạt độ giãn lớn nhất.](figs/05-vi.svg)

## Một cái bàn cho mọi chỗ

Ăn xúp xong, bác chăn cừu lại nhớ đến cái bàn của mình. Ở truyện 2.4, bác đưa ra mức chênh lệch độ cao dưới chân bàn, và câu đáp là một vòng tròn quanh một cây cọc. Nhưng bác thích mỗi hôm ăn ở một chỗ, mà bàn thì chỉ có một. Có vòng tròn nào đủ nhỏ cho mọi chỗ không?

Nếu mức nào bác đưa ra cũng được đáp bằng một bán kính dùng chung cho mọi chỗ, ta nói hàm số **liên tục đều**. Còn với hàm số liên tục, bán kính ở mỗi chỗ có thể một khác.

Lấy mảnh đất có độ cao $\frac{xy}{100}$. Trong đồng cỏ tròn kể cả hàng rào, khi dời $s$ bước từ $(x;\ y)$ đến $(x';\ y')$ thì mỗi số thay đổi nhiều nhất $s$, và không số nào vượt quá $100$. Tích thay đổi qua hai chặng, trước là $y$, sau là $x$:

$$x'y'-xy\;=\;(x'-x)\,y'+x\,(y'-y)$$

Mỗi phần có độ lớn nhiều nhất là $100s$. Vậy độ cao thay đổi nhiều nhất $\frac{100s+100s}{100}=2s$. Nếu bác đòi chênh lệch chưa đến một bước thì bán kính $\frac12$ dùng được ở khắp nơi, từ bên này rào sang bên kia rào. Bây giờ cứ cho mảnh đất ấy kéo dài vô tận, rồi đi thật xa về phía đông:

| Bàn đặt ở | Dời về phía bắc | Độ cao trước | Độ cao sau |
|---|---:|---:|---:|
| $(100;\ 0)$ | 1 | 0 | 1 |
| $(1000;\ 0)$ | 1/10 | 0 | 1 |
| $(10\,000;\ 0)$ | 1/100 | 0 | 1 |

Chỗ nào cũng vẫn có vòng tròn riêng, nhưng các vòng nhỏ dần về $0$, và không cái bàn nào dùng được cho tất cả. Trong một đồng cỏ compact thì không thể có chuyện ấy. Ở đó hàm số liên tục nào cũng liên tục đều, và đây là định lý **Heine-Cantor**.

Giả sử điều ấy sai với một mức $\varepsilon$ nào đó. Khi ấy không bán kính nào dùng được, bán kính $\frac1k$ cũng không. Vậy với mỗi $k$ có hai con cừu cách nhau dưới $\frac1k$ mà độ cao chênh nhau ít nhất $\varepsilon$. Trong mỗi cặp, gọi một con là con thứ nhất, con kia là con thứ hai. Theo truyện 2.3, có vô số con thứ nhất dồn về một chỗ $a$ của đồng cỏ. Con thứ hai của những cặp ấy cũng tiến đến $a$, vì mỗi con chỉ cách bạn cùng cặp chưa đến $\frac1k$. Mặt đất liên tục tại $a$, nên độ cao của cả hai con đều tiến đến $f(a)$, và độ chênh tiến đến $0$. Nhưng độ chênh lúc nào cũng ít nhất là $\varepsilon$. Mâu thuẫn.

![Hình 6. Bên trái, một cỡ vòng tròn dùng được cho cả đồng cỏ. Bên phải, đồng cỏ dài vô tận, và với cùng một mức bác đưa ra, vòng tròn nhỏ dần, còn khoảng 1, 1/10 rồi 1/100 bước. Các vòng tròn được vẽ to hơn thật so với đồng cỏ.](figs/06-vi.svg)

![Hình 7. Hai con của cặp sau đứng gần nhau hơn hai con của cặp trước, và các cặp cùng dồn về a. Khi ấy hai độ cao phải có chung một giới hạn. Chấm xanh là con thứ nhất, chấm đen là con thứ hai.](figs/07-vi.svg)

Ánh xạ tuyến tính $T$ thì không cần hàng rào, vì dời đi $s$ bước thì ở đâu $T(x)$ cũng thay đổi nhiều nhất $\lVert T\rVert s$. Đến Chương 10, định lý này sẽ giúp đo lượng đất trong một quả đồi: ta cắt mặt đất thành những ô vuông nhỏ, và một cỡ ô dùng được cho tất cả.

## Con đường đã đi

![Hình 8. Từ phần thưởng đến hai định lý.](figs/08-vi.svg)

Kể cả hàng rào thì con dê ngồi đúng chỗ cao nhất. Nhưng tấm thiếp ghi là "con cừu", nên chẳng ai được quả chuông. Lúc bác chăn cừu tìm đến thì không thấy quả chuông đâu nữa, còn con dê đang nhai một thứ gì đó kêu leng keng.

Có hai con cừu không hay biết gì về cuộc thi. Một con nằm tận phía tây đồng cỏ, một con nằm tận phía đông, và đã ba ngày nay con nọ gọi con kia. Ở giữa chúng là một đám cây kế đầy gai. Liệu chúng có gặp được nhau không?

## Bí mật toán học

> **Định lý giá trị lớn nhất, nhỏ nhất:** nếu $K\subseteq\mathbb R^n$ là tập compact khác rỗng và $f:K\to\mathbb R$ liên tục thì trong $K$ có những điểm $p$ và $q$ sao cho $f(p)\le f(x)\le f(q)$ với mọi $x$ trong $K$.
>
> **Liên tục đều:** với mỗi $\varepsilon>0$ có một $\delta>0$ dùng chung cho mọi điểm, sao cho $\lvert f(x)-f(y)\rvert<\varepsilon$ với mọi $x$ và $y$ trong tập hợp thỏa mãn $\lVert x-y\rVert<\delta$.
>
> **Heine-Cantor:** hàm số liên tục trên một tập compact thì liên tục đều.

Cách đọc các ký hiệu: $f:K\to\mathbb R$ nghĩa là $f$ cho mỗi điểm của $K$ một số thực. Các chữ $p$ và $q$ chỉ các điểm, còn $f(p)$ và $f(q)$ là giá trị nhỏ nhất và giá trị lớn nhất. Trong khung thứ hai, $\delta$ có thể phụ thuộc vào $\varepsilon$, nhưng không phụ thuộc vào $x$ và $y$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giá trị lớn nhất | Con dê trên cọc của nó | Phải đạt được tại một điểm nào đó |
| Đóng, bị chặn, liên tục | Ba đồng cỏ bị phá | Xem đủ cả ba rồi hãy đi tìm chỗ cao nhất |
| Chứng minh bằng cảnh chen chúc | Cừu đứng trong những dải ngày càng mỏng dưới mức trần | Biết rằng có chỗ cao nhất, chưa biết ở đâu |
| Độ giãn lớn nhất | Một vector trên đường tròn | Chuẩn của ánh xạ tuyến tính đạt được tại một vector nào đó |
| Liên tục đều | Một cái bàn cho cả đồng cỏ | Cắt mặt đất thành các ô vuông nhỏ bằng nhau |

## Thử nghĩ xem

1. Hàm số $x^2+y^2$ có giá trị lớn nhất trên hình vuông gồm các chỗ $0\le x\le1$ và $0\le y\le1$ không? Còn trên hình vuông ấy khi bỏ đi bốn cạnh?
2. Cho $A$ là một tập đóng khác rỗng, và con dê ngồi ở ngoài $A$. Vì sao trong $A$ có một chỗ gần con dê nhất, ngay cả khi $A$ dài vô tận?
3. Độ cao $\dfrac1{x^2+y^2}$ trên hình tròn bán kính $1$ bỏ đi tâm là một hàm liên tục. Hàm ấy có liên tục đều không?

::: {.answers}
**Lời giải.** 1. Kể cả các cạnh thì hình vuông compact, và giá trị lớn nhất là $2$, ở góc $(1;\ 1)$. Không kể các cạnh thì không có: các giá trị gần $2$ bao nhiêu cũng được mà không bao giờ bằng $2$. 2. Lấy một chỗ $b$ tùy ý của $A$. Chỉ những chỗ trong hình tròn đóng quanh con dê, có $b$ nằm trên đường biên, mới có thể gần hơn. Phần này của $A$ đóng và bị chặn, nên khoảng cách, vốn là hàm liên tục, có giá trị nhỏ nhất trên đó. 3. Không. Trên một lối thẳng vào tâm, ở các khoảng cách $\frac1k$ và $\frac1{k+1}$, độ cao là $k^2$ và $(k+1)^2$. Chúng chênh nhau $2k+1$, dù hai chỗ gần nhau bao nhiêu cũng được.
:::

## Ghi chú lịch sử

**Một bang cao nhất ở đâu?** Chỗ cao nhất của bang Connecticut ở Mỹ không phải là một đỉnh núi. Cục Khảo sát Địa chất Mỹ ghi đó là núi Frissel, trên sườn phía nam, ngay tại đường ranh giới bang, cao 2380 feet, khoảng 725 m. Ngọn núi còn cao lên nữa, nhưng đỉnh của nó thuộc bang bên cạnh. Ở bang Delaware, chỗ cao nhất cũng nằm trên đường ranh giới, ở một con đường, cao 448 feet, khoảng 137 m. Ai bỏ đường ranh giới ra, như ngôi làng kia bỏ hàng rào ra, thì sẽ không tìm thấy chỗ cao nhất trên một sườn dốc như thế.

*Nguồn: United States Geological Survey, "Elevations and Distances in the United States".*

**Một bán kính cho tất cả.** Eduard Heine dùng cụm từ "liên tục đều" trong một bài báo năm 1872 về những điều cơ bản của lý thuyết hàm số. Trong bài ấy ông chứng minh rằng hàm số liên tục trên một đoạn đóng và bị chặn có tính chất này. Trước đó, Peter Gustav Lejeune Dirichlet đã chứng minh điều ấy trong các bài giảng về tích phân, nhưng mãi đến năm 1904, rất lâu sau khi ông mất, các bài giảng mới được in. Định lý mang tên Heine và Cantor.

*Nguồn: E. Heine, "Die Elemente der Functionenlehre", Journal für die reine und angewandte Mathematik 74 (1872), tr. 184; G. Lejeune Dirichlet, "Vorlesungen über die Lehre von den einfachen und mehrfachen bestimmten Integralen", do G. Arendt biên tập, Braunschweig 1904.*
