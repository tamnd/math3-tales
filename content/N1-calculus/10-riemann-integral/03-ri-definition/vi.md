---
title: Hai cái giá gặp nhau
form: 2
quote: "Đồng tiền nhỏ nhất của tôi là một xu. Chỗ tôi còn ngờ thì nhỏ hơn thế nhiều."
by: "Giáo sư Abel, chiếc ví để trên bàn"
---

Tờ giấy của Sở Đường Bộ chỉ có một dòng để ghi giá, mà lại có hai người chờ điền. Cô bé Alice cầm giá đo từ trong: cô đặt ván lên cánh đồng, trong mỗi dải ván sâu hết mức mà không chạm nước, và cứ $3$ đồng vàng một trăm mét vuông thì ván ra được một cái giá. Bà Rood cầm giá đo từ ngoài, tính theo những tấm vải trùm kín cả cánh đồng. Cuối tờ giấy có ghi quy định: hai giá chưa bằng nhau thì không ai được ký.

"Thế thì cắm thêm cọc," Oliver nói. Trên xe còn đầy cọc. Họ chia cánh đồng thành mười dải bằng nhau, rồi một trăm dải, rồi một nghìn dải, và đến tối vẫn chưa ai được ký.

| Số dải | Giá của ván | Giá của vải | Chênh nhau |
|---:|---:|---:|---:|
| 10 | 145,50 | 175,50 | 30 |
| 100 | 158,505 | 161,505 | 3 |
| 1000 | 159,85005 | 160,15005 | 0,30 |

Chia thành $n$ dải bằng nhau thì hai giá chênh nhau $\frac{300}n$ đồng, và số này không bao giờ bằng $0$. Chia dải to dải nhỏ cũng chẳng ăn thua, vì cánh đồng càng xa cổng càng sâu, nên trong dải nào vải cũng dài hơn ván. Không hàng cọc nào làm cho hai giá bằng nhau được. Vậy mà ai cũng thấy ở đây chỉ có một cái giá thôi. Cảm giác ấy thật ra có nghĩa là gì?

## Hai đám chấm trên một đường thẳng

Bà Rood kẻ một đường thẳng để ghi giá. Với mỗi hàng cọc, bà chấm một chấm cam ở giá của ván và một chấm xanh ở giá của vải. Truyện trước đã cho biết vì sao không chấm cam nào nằm bên phải một chấm xanh: có hai hàng cọc thì ta gộp hết cọc của cả hai lại.

![Hình 1. Giá đo từ trong màu cam, giá đo từ ngoài màu xanh, ứng với sáu hàng cọc. Hai đám chấm không bao giờ lẫn vào nhau.](figs/01-vi.svg)

Không có chấm cam nào là cuối cùng. Bạn chọn chấm nào thì thêm cọc vào cũng có một chấm khác nằm xa hơn về bên phải. Nhưng trước mặt đám cam có những bức tường: mỗi chấm xanh là một số mà không chấm cam nào vượt qua. Một chương trước đã chứng tỏ rằng trong tất cả các bức tường như thế, có một bức đứng gần bên trái nhất. Đó là số bé nhất mà không chấm cam nào vượt qua. Ta gọi số ấy là **giá trong tốt nhất**. Cũng như thế, có một số lớn nhất mà không chấm xanh nào xuống thấp hơn, và đó là **giá ngoài tốt nhất**.

![Hình 2. Đám chấm đo từ trong không có chấm cuối cùng, nhưng có một bức tường gần nhất. Đó là số bé nhất mà không chấm nào trong đám vượt qua.](figs/02-vi.svg)

Bây giờ ta có hai số, thay cho hai đám chấm. Số thứ nhất không thể lớn hơn số thứ hai. Thật vậy, bạn cầm một chấm xanh bất kỳ. Chấm ấy là một bức tường trước đám cam, mà giá trong tốt nhất là bức tường gần nhất, nên giá trong tốt nhất không nằm bên phải chấm xanh ấy. Với chấm xanh nào cũng thế, nên không chấm xanh nào thấp hơn giá trong tốt nhất. Mà giá ngoài tốt nhất là số lớn nhất có tính chất ấy.

Còn lại hai khả năng. Hoặc giữa hai số có một kẽ hở, và khi ấy chẳng ai nói được mảnh đất đáng giá bao nhiêu. Hoặc hai số trùng nhau.

![Hình 3. Ở trên, giữa hai đám chấm còn một kẽ hở, thêm bao nhiêu cọc cũng vậy. Ở dưới, hai đám có chung một bức tường. Chỉ khi ấy mảnh đất mới có một giá.](figs/03-vi.svg)

**Hai cái giá gặp nhau khi giá trong tốt nhất bằng giá ngoài tốt nhất.** Cảm giác lúc nãy có nghĩa là như thế. Không cần một hàng cọc nào phải tự mình đưa hai giá về một chỗ.

## Cuộc đánh cược

Nhưng làm sao biết được hai số ấy có bằng nhau không? Chẳng ai ghi ra hết mọi hàng cọc rồi đi tìm bức tường được. Giáo sư Abel có cách, và cách ấy là một cuộc đánh cược. "Tôi nói ra một độ chênh," ông bảo, "còn cô tìm cho tôi một hàng cọc để hai giá cách nhau ít hơn thế."

Ông nói một đồng vàng. Alice đã biết công thức $\frac{300}n$, nên cô chọn $301$ dải. Ông nói một xu, tức là một phần trăm đồng vàng. Cô chọn $30\,001$ dải. Dưới một xu thì không còn đồng tiền nào nữa, và Oliver đã với tay lấy bút. Nhưng giáo sư nói tiếp: một phần mười xu.

| Độ chênh giáo sư nói ra | Số dải bằng nhau đủ dùng |
|---:|---:|
| 1 đồng vàng | 301 |
| 0,01 đồng vàng | 30 001 |
| 0,001 đồng vàng | 300 001 |

![Hình 4. Phần còn ngờ giữa ván và vải khi có 4, 8 và 16 dải. Dồn lại thì thành một cột, mỗi lần cột lại hẹp đi một nửa.](figs/04-vi.svg)

Sao đến một xu rồi mà ông còn chưa chịu? Giả sử ông dừng ở đó. Biết đâu giữa hai giá tốt nhất vẫn còn một kẽ hở nửa xu mà ông không hay. Nhưng giả sử Alice thắng **với mọi độ chênh mà ông có thể nói ra**. Khi ấy không có kẽ hở nào cả. Bởi vì kẽ hở nào cũng có bề rộng, nửa xu chẳng hạn. Mọi chấm cam nằm bên trái kẽ hở, mọi chấm xanh nằm bên phải, nên với hàng cọc nào hai giá cũng chênh nhau ít nhất nửa xu. Ông chỉ cần nói một phần tư xu là Alice thua. Vậy ai lần nào cũng thắng thì người ấy đã chứng tỏ được rằng hai cái giá gặp nhau.

Ai đi trước, ai đi sau là chuyện quan trọng. Ông nói độ chênh trước, rồi cô mới tìm cọc. Nếu cô phải cắm cọc trước, cắm một lần cho xong, thì cô thua ngay: với $301$ dải vẫn còn chênh gần một đồng vàng, và ông chỉ việc nói một xu. Không ai bắt cô phải có một hàng cọc dùng cho mọi trường hợp. Cô cần có câu trả lời cho từng con số của ông.

![Hình 5. Cuộc đánh cược theo đúng thứ tự và theo thứ tự ngược. Theo đúng thứ tự thì Alice biết con số rồi mới trả lời.](figs/05-vi.svg)

## Cược như thế có công bằng không

Hay là đòi hỏi như thế thì quá đáng? Liệu có mảnh đất nào mà hai giá tốt nhất bằng nhau, thế mà Alice vẫn thua? Không có, và để thấy điều đó ta lại cần đến hàng cọc thứ ba.

Giả sử cả hai giá tốt nhất đều là $160$ đồng, và giáo sư nói một đồng vàng. Số $159{,}50$ bé hơn giá trong tốt nhất, nên không phải là bức tường: có một chấm cam nào đó nằm bên phải số ấy. Ta được hàng cọc thứ nhất. Với cánh đồng của ta thì $300$ dải bằng nhau là đủ. Số $160{,}50$ lớn hơn giá ngoài tốt nhất, nên có một chấm xanh nào đó nằm bên trái số ấy. Ta được hàng cọc thứ hai, chẳng hạn $301$ dải. Hai hàng này chỉ chung nhau cọc đầu và cọc cuối, và chẳng hàng nào cần phải tốt ở cả hai phía. Bây giờ gộp hết cọc lại. Ván không ít đi, vải không nhiều lên, nên cả hai giá đều nằm giữa $159{,}50$ và $160{,}50$, chênh nhau chưa tới một đồng. Cứ chia đôi độ chênh mà ông nói rồi làm như thế ở cả hai phía thì số nào cô cũng thắng.

![Hình 6. Một hàng tốt ở phía trong, một hàng tốt ở phía ngoài. Gộp hết cọc lại thì tốt ở cả hai phía.](figs/06-vi.svg)

Vậy cuộc cược và hai giá tốt nhất nói cùng một điều, một đằng nói bằng những hàng cọc chỉ tận tay được, một đằng nói bằng hai con số mà chẳng ai phải đi tìm. Trong các truyện sau ta sẽ dùng cuộc cược.

## Một ký hiệu cho cái giá

Từ đây ta chỉ nói đến những mảnh đất có chiều sâu bị chặn, vì nếu không thì chẳng tấm vải nào đủ dài. Khi hai số tốt nhất bằng nhau, mảnh đất gọi là **khả tích**, và số chung ấy là **tích phân** của nó. Nói thế về diện tích cũng được, về giá tiền cũng được, vì giá tiền chỉ là diện tích nhân với $\frac3{100}$. Nhìn ký hiệu tích phân, ta vẫn thấy nó từ đâu mà ra. Người ta cộng các dải lại, mỗi dải lấy chiều sâu nhân với một bề rộng nhỏ. Chữ "summa", nghĩa là tổng, chỉ còn giữ lại chữ S kéo dài, viết như thế này: $\int$.

$$\int_0^{100}\Big(20+\frac{x^2}{100}\Big)\,dx=5333\tfrac13.$$

Đọc là: từ $0$ đến $100$, cộng chiều sâu nhân bề rộng của các dải. Số ở dưới là chỗ con đường bắt đầu, số ở trên là chỗ con đường kết thúc. Còn $dx$ là để nhắc tới bề rộng của một dải dọc theo $x$. Nhờ đó ta biết chữ nào chạy dọc con đường, và chữ ấy muốn đặt tên gì cũng được. Bạn gọi số mét tính từ cổng là $t$ thì cánh đồng vẫn là cánh đồng ấy.

![Hình 7. Các phần của ký hiệu. Chữ S dài bảo ta cộng lại, chiều sâu là chiều cao của một dải, còn dx nhắc tới bề rộng của dải.](figs/07-vi.svg)

Cuộc cược cho biết là có một số. Còn số ấy bằng bao nhiêu thì cuộc cược không nói. Con số $5333\frac13$ là nhờ các khối lập phương ở truyện đầu: ta đã thấy số ấy nằm giữa ván và vải với mọi số dải bằng nhau, mà giữa hai đám chấm đã gặp nhau thì chỉ có chỗ cho một số. Cứ $3$ đồng vàng một trăm mét vuông thì được $160$ đồng. Một dải đất thẳng sâu $20$ mét thì còn dễ hơn. Ván và vải ở đó là cùng một hình chữ nhật, chỉ hai cọc là đủ, và giá là $60$ đồng, khỏi phải cược.

Bà Rood viết số $160$ rồi ngả mũ chào tờ giấy. Giáo sư đếm tiền và nhìn lại cái bảng. Muốn thêm một chữ số nữa thì phải dùng gấp mười lần số cọc. Để chứng minh thì cuộc cược rất tốt, còn để tính ra một cái giá thì nó chậm.

::: {.verse}
**Đánh cược**

| "Chênh một đồng," ông đố.
| Cô cắm cọc xong liền.
| "Chênh một xu," ông tiếp.
| Xe chở cọc chạy lên.
|
| "Bé hơn xu thì sao?"
| "Số nào ông cứ nói.
| Tôi nghe số xong rồi
| mới đi tìm cọc mới."
|
| Hàng nào giá cũng lệch,
| chẳng hàng nào bằng nhau.
| Lần nào cô cũng thắng
| thì kẽ hở còn đâu!
:::

## Con đường đã đi

![Hình 8. Hai đám chấm cho hai con số. Hai số có bằng nhau không thì cuộc cược trả lời, còn bằng bao nhiêu thì cần một lý do riêng.](figs/08-vi.svg)

Sáng hôm sau có thư của Sở Đường Bộ. Thư viết rằng dọc sông Dài còn nhiều cánh đồng nữa, cánh đồng thì nhấp nhô như đồi, cánh đồng thì gãy thành bậc, và phần lớn chẳng ai có công thức nào giống như $\frac{300}n$. Alice phải cược lại từ đầu với từng cánh đồng một, hay chỉ nhìn hình dáng cánh đồng là biết chắc mình thắng?

## Bí mật toán học

> **Tích phân.** Cho $f$ bị chặn trên $[a;b]$. **Tích phân dưới** $L(f)$ là cận trên đúng của mọi tổng dưới $L(f,P)$, **tích phân trên** $U(f)$ là cận dưới đúng của mọi tổng trên $U(f,P)$. Với mọi phân hoạch $P$,
>
> $$L(f,P)\le L(f)\le U(f)\le U(f,P).$$
>
> Nếu $L(f)=U(f)$ thì $f$ **khả tích** theo nghĩa Riemann, và giá trị chung ấy là tích phân
>
> $$\int_a^bf(x)\,dx.$$
>
> **Tiêu chuẩn Riemann.** Hàm số $f$ bị chặn trên $[a;b]$ là khả tích khi và chỉ khi với mọi $\varepsilon>0$ đều có một phân hoạch $P$ sao cho
>
> $$U(f,P)-L(f,P)<\varepsilon.$$
>
> **Giới hạn của các tổng.** Nếu $P_1,P_2,P_3,\ldots$ là các phân hoạch với $U(f,P_n)-L(f,P_n)\to0$ thì $f$ khả tích, và cả $L(f,P_n)$ lẫn $U(f,P_n)$ đều có giới hạn là tích phân ấy.

Cách đọc các ký hiệu: $\varepsilon$ là độ chênh được nói ra, một số dương bé tùy ý. $P$ được phép phụ thuộc vào $\varepsilon$. $\int_a^b$ đọc là "tích phân từ $a$ đến $b$". Cận trên đúng là số bé nhất mà không phần tử nào của tập hợp vượt qua, cận dưới đúng là số lớn nhất mà không phần tử nào xuống thấp hơn.

Vì sao điều cuối cùng đúng: tích phân nằm giữa $L(f,P_n)$ và $U(f,P_n)$. Vậy mỗi tổng cách tích phân không quá $U(f,P_n)-L(f,P_n)$, mà hiệu này tiến về $0$.

Nếu $f$ là hàm hằng có giá trị $c$ thì tổng dưới nào, tổng trên nào cũng bằng $c(b-a)$, và tích phân cũng vậy. Với $f(x)=x^2$ trên $[0;1]$ và $n$ đoạn bằng nhau, hiệu của hai tổng là $\frac1n$, và $\int_0^1x^2\,dx=\frac13$. Tất cả chỉ dành cho hàm số bị chặn, vì hàm số không bị chặn thì không có tổng dưới hoặc không có tổng trên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tích phân dưới, tích phân trên | Bức tường gần nhất trước đám chấm | Đổi mọi hàng cọc thành hai con số |
| Khả tích | Hai đám chấm chung một bức tường | Nói được khi nào một hình cong có diện tích |
| Tiêu chuẩn Riemann | Bạn nói độ chênh, tôi tìm cọc | Chứng minh bằng một hàng cọc cho từng số |
| Thứ tự trước sau | Nói một xu trước, rồi mới cắm cọc | Khỏi đòi một hàng cọc dùng cho mọi số |
| $\int\ldots dx$ | Chữ S dài phủ lên nhiều dải mỏng | Viết diện tích, giá tiền, quãng đường |

## Thử nghĩ xem

1. Ở một mảnh đất, với một hàng cọc nào đó, ván che $237$ mét vuông và vải che $238$. Mảnh đất ấy khả tích. Bạn biết gì về tích phân của mảnh đất?
2. Alice thắng khi cược một đồng vàng, nửa đồng vàng và một xu. Mảnh đất có khả tích không?
3. Một hình tam giác có chiều sâu $x$ với $x$ từ $0$ đến $1$. Chia thành $n$ dải bằng nhau thì ván được $\frac12-\frac1{2n}$, vải được $\frac12+\frac1{2n}$. Cần bao nhiêu dải để thắng độ chênh một phần trăm? Và $\int_0^1x\,dx$ bằng bao nhiêu?

::: {.answers}
**Lời giải.** 1. Tích phân nằm giữa $237$ và $238$. Vậy nếu nói $237{,}5$ thì sai nhiều nhất nửa mét vuông. 2. Chưa ai biết được. Có thể vẫn còn một kẽ hở nửa xu. Cô phải có câu trả lời cho mọi số dương. 3. Hai tổng chênh nhau $\frac1n$, nên $101$ dải là đủ. Với số nào cũng làm được như thế, nên hình tam giác khả tích. Số $\frac12$ nằm giữa mọi lần đặt ván và trải vải ấy, vậy tích phân bằng $\frac12$, đúng bằng nửa hình vuông.
:::

## Ghi chú lịch sử

**Chữ S kéo dài.** Ngày 29 tháng 10 năm 1675, trong một bản thảo không công bố, Gottfried Wilhelm Leibniz viết: "Utile erit scribi $\int$ pro omnia", nghĩa là viết $\int$ thay cho *omnia* thì sẽ có ích. Trước đó, muốn cộng những gì lại thì ông viết "omn." ở đằng trước, viết tắt của *omnia*, "tất cả". Cũng trong câu ấy ông giải thích rằng ký hiệu mới có nghĩa là *summa*, tức là tổng. Khoảng hai tuần sau, ngày 11 tháng 11, lần đầu tiên ông viết $dx$ ở phía sau. Người công bố hai bản thảo này đầu tiên là Gerhardt.

*Nguồn: J. Miller, "Earliest Uses of Symbols of Calculus", MacTutor History of Mathematics Archive.*
