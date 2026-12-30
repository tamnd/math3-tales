---
title: Câu đáp nhanh có thể sai
form: 2
quote: "Cháu hỏi hai người, cả hai đều bảo không. Chưa lần nào cháu xin phép mà được chắc ăn đến thế."
by: "Oliver, nói về quả lê cuối mùa"
---

Quả lê cuối cùng trong năm còn treo trên cây nhà ông Pirrakarr, và Oliver hỏi xin. "Không được," ông Pirrakarr bảo. "Không được," Alice bảo, vì cô nhìn thấy quả lê trước. Oliver nghĩ một lát. Ở thung lũng này người ta viết "không" là $-1$. Cậu có hai cái $-1$, bèn đem nhân với nhau. Rồi cậu ăn quả lê.

Ông Pirrakarr vốn ra đây để giúp hai bạn trả lời câu hỏi mang từ đồi bên kia về: trên mặt đồng hồ $15$ vạch, $2$ có phải là số chính phương không? Luật chỉ nói về số nguyên tố, mà $15$ là $3\cdot5$. "Thì cứ hỏi số $3$ với số $5$," ông vừa mới bảo, "rồi nhân hai câu trả lời lại." Giờ nhìn cái cuống lê trong tay Oliver, ông không còn tin lắm vào lời khuyên của mình.

Đem nhân hai tiếng "không" rồi gọi đó là "có", liệu có được không?

![Hình 1. Hai tiếng không, và cách Oliver xử lý chúng.](figs/01-vi.svg)

::: {.verse}
**Quả lê cuối mùa**

| Quả lê chín mọng cuối mùa,
|   ông rằng: "Không được," cô hùa: "Cũng không."
| Cậu chàng đứng ngẩn mà trông,
|   trong đầu trừ cộng lòng vòng hồi lâu.
| Hai trừ nhân lại với nhau
|   là ra dấu cộng, trước sau rõ ràng.
| Quả lê vào bụng gọn gàng,
|   hai người đứng cạnh vẫn đang lắc đầu.
:::

## Mặt đồng hồ có hai chủ

Muốn biết một số đứng ở đâu trên mặt đồng hồ $15$ vạch, chỉ cần biết nó đứng ở đâu trên mặt $3$ vạch và mặt $5$ vạch. Đó là định lý thặng dư Trung Hoa. Với số chính phương cũng vậy. Nếu $a$ dừng cùng chỗ với $x^2$ trên mặt đồng hồ lớn thì trên hai mặt nhỏ cũng thế. Ngược lại, nếu $a$ là số chính phương trên cả hai mặt nhỏ thì có thể ghép hai căn thành một căn cho mặt $15$ vạch. Lấy số $4$. Trên mặt $3$ vạch nó dừng ở $1$, tức là $1\cdot1$, còn trên mặt $5$ vạch nó là $2\cdot2$. Bây giờ tìm một số dừng ở $1$ trên mặt $3$ vạch và dừng ở $2$ trên mặt $5$ vạch. Đó là $7$, và đúng là $7\cdot7=49$ dừng ở $4$ trên mặt $15$ vạch. Vậy $a$ là số chính phương trên mặt $15$ vạch khi và chỉ khi cả hai mặt nhỏ đều nói có.

Ta hãy hỏi tất cả các số không có ước chung với $15$. Với những số còn lại, $3$ hoặc $5$ sẽ trả lời $0$, chẳng phải có mà cũng chẳng phải không. Dấu cộng là có, dấu trừ là không, và ta cũng nhân hai dấu lại như Oliver.

| $a$ | Mặt $3$ vạch | Mặt $5$ vạch | Nhân lại | Số chính phương trên mặt $15$ vạch? |
|:---:|:---:|:---:|:---:|:---|
| 1 | $+$ | $+$ | $+$ | có |
| 2 | $-$ | $-$ | $+$ | không |
| 4 | $+$ | $+$ | $+$ | có |
| 7 | $+$ | $-$ | $-$ | không |
| 8 | $-$ | $-$ | $+$ | không |
| 11 | $-$ | $+$ | $-$ | không |
| 13 | $+$ | $-$ | $-$ | không |
| 14 | $-$ | $+$ | $-$ | không |

Quả lê của Oliver nằm ở hàng $a=2$ và hàng $a=8$. Hai tiếng "không" thành một dấu cộng, mà dấu cộng ấy sai. Nhưng hãy nhìn các dấu trừ. Tích bằng $-1$ nghĩa là có một bên đã nói không, và chỉ cần một bên nói không là đủ. Như vậy cái tích này là một vị quan tòa có tật lạ. Ông ta nói "không" thì chắc chắn là không, còn nói "có" thì chỉ nghĩa là "có lẽ".

![Hình 2. Mặt đồng hồ mười lăm vạch. Với 2 và 8, tích bằng 1, nhưng trên mặt này hai số ấy không phải là số chính phương.](figs/02-vi.svg)

Giáo sư Abel cho biết cái tích ấy có tên. Với một số lẻ $n$, ta hỏi từng thừa số nguyên tố của $n$ về $a$ rồi nhân các câu trả lời lại. Số nguyên tố nào có mặt hai lần trong $n$ thì hỏi hai lần. Kết quả gọi là **ký hiệu Jacobi**, cũng viết là $\left(\frac an\right)$, y như dấu cho số nguyên tố. Khi $n$ nguyên tố thì nó đúng là dấu cũ. Nó cũng không phải là phân số. Nếu $a$ và $n$ có ước chung thì nó bằng $0$, vì số nguyên tố chia hết cả hai trả lời là $0$.

"Thế cần gì một ông quan tòa chỉ đáng tin khi nói 'không' ạ?" Alice hỏi.

## Luật chẳng để ý

Muốn tìm ký hiệu này theo định nghĩa thì phải tách $n$ ra thừa số nguyên tố. Có những số ba trăm chữ số đến nay chưa ai tách được. Nhưng biết đâu có thể tìm ra ký hiệu mà không cần đến các số nguyên tố?

Ta thử lật ngược $\left(\frac{77}{15}\right)$. Ta có $77=7\cdot11$ và $15=3\cdot5$. Dấu của tích bằng tích các dấu, nên phải lật ngược bốn cặp số nguyên tố: $7$ với $3$, $7$ với $5$, $11$ với $3$, $11$ với $5$. Lật một cặp chỉ làm đổi dấu khi cả hai số chia cho $4$ đều dư $3$. Chuyện đó xảy ra với cặp $7$ và $3$, rồi với cặp $11$ và $3$. Đổi dấu hai lần thì lại như cũ. Vậy $\left(\frac{77}{15}\right)=\left(\frac{15}{77}\right)$.

Nói chung, giả sử số ở trên có $A$ thừa số nguyên tố chia cho $4$ dư $3$, còn số ở dưới có $B$ thừa số như thế. Dấu đổi $A\cdot B$ lần, và $A\cdot B$ chỉ là số lẻ khi cả $A$ lẫn $B$ đều lẻ.

Không biết các thừa số thì có biết được $A$ lẻ hay chẵn không? Ta nhân dần các thừa số của số ở trên và theo dõi số dư. Thừa số dư $1$ không làm số dư thay đổi. Thừa số dư $3$ thì đổi $1$ thành $3$, đổi $3$ thành $1$, vì $3\cdot3=9$. Vậy nếu số thừa số dư $3$ là số lẻ thì cả tích dư $3$, nếu là số chẵn thì cả tích dư $1$. Số $77$ có hai thừa số như thế nên dư $1$, số $15$ có một nên dư $3$. Cho nên dấu đổi nếu cả hai số ở trên và ở dưới chia cho $4$ đều dư $3$, còn lại thì giữ nguyên. Đó đúng là luật cũ, mà không ai phải biết các thừa số nguyên tố.

![Hình 3. Bốn cặp số nguyên tố của 77 và 15, cùng số dư khi chia cho 4. Dấu đổi hai lần, thành ra không đổi.](figs/03-vi.svg)

Quy tắc cho số $2$ cũng giữ được theo cách ấy. Khi $2$ đứng trên $n$, dấu là cộng nếu $n$ chia cho $8$ dư $1$ hoặc $7$, là trừ nếu dư $3$ hoặc $5$. Ta lại nhân các số dư. Hai thừa số cùng cho dấu trừ thì tích cho dấu cộng, vì $3\cdot3=9$, $3\cdot5=15$ và $5\cdot5=25$ đều dư $1$ hoặc $7$. Một trừ một cộng thì tích cho dấu trừ, chẳng hạn $3\cdot7=21$ dư $5$.

## Đi xuống cầu thang

Ngày đầu tiên, ta muốn biết $219$ có là số chính phương trên mặt đồng hồ $383$ vạch không, và đã phải tách $219$ ra. Bây giờ là một cầu thang dài hơn: $1001$ có là số chính phương trên mặt đồng hồ $9907$ vạch không? Số $9907$ là số nguyên tố. Oliver đã đem chia nó cho mọi số nguyên tố nhỏ hơn $100$, và thế là đủ, vì $100\cdot100$ đã lớn hơn nó. Ta làm đi làm lại ba việc: bỏ thừa số $2$, lật ngược, rút gọn.

| Ký hiệu | Việc phải làm | Dấu |
|:---|:---|:---:|
| $\left(\frac{1001}{9907}\right)$ | $1001$ dư $1$: lật ngược, và $9907$ dừng ở $898$ | $+$ |
| $\left(\frac{898}{1001}\right)$ | $898=2\cdot449$, và $1001=8\cdot125+1$ | $+$ |
| $\left(\frac{449}{1001}\right)$ | $449$ dư $1$: lật ngược, và $1001$ dừng ở $103$ | $+$ |
| $\left(\frac{103}{449}\right)$ | $449$ dư $1$: lật ngược, và $449$ dừng ở $37$ | $+$ |
| $\left(\frac{37}{103}\right)$ | $37$ dư $1$: lật ngược, và $103$ dừng ở $29$ | $+$ |
| $\left(\frac{29}{37}\right)$ | $29$ dư $1$: lật ngược, và $37$ dừng ở $8$ | $+$ |
| $\left(\frac{8}{29}\right)$ | $8=2\cdot2\cdot2$, và $29=8\cdot3+5$: đổi dấu ba lần | $-$ |

Câu trả lời là không, $1001$ không phải là số chính phương trên mặt đồng hồ $9907$ vạch. Suốt dọc đường không ai để ý rằng $1001$ là $7\cdot11\cdot13$. Các số nhỏ đi nhanh như khi ta chia đi chia lại để tìm ước chung. Ngay cả với ba trăm chữ số cũng chỉ mất vài nghìn bước, máy tính làm xong trước khi ta kịp ngồi xuống ghế.

Thế còn cái tật của ông quan tòa? Dọc đường có những số không nguyên tố, như $1001$ đứng ở dưới trong hàng thứ hai. Chẳng sao cả. Ở đó ta không hề nói số nào là số chính phương. Ta chỉ nói ký hiệu này bằng ký hiệu kế tiếp. Cuối cùng ta được đúng ký hiệu ban đầu, mà ký hiệu ấy có số nguyên tố ở dưới. Ở đó, tiếng "có" cũng tin được.

![Hình 4. Cầu thang từ 9907 xuống 8. Mỗi bậc là một lần lật ngược rồi rút gọn, hoặc một lần bỏ thừa số 2.](figs/04-vi.svg)

## Câu trả lời sai dùng để làm gì

Ông Pirrakarr nói ông thích một vị quan tòa mà lúc sai thì bắt được quả tang hơn. Oliver, vốn có ít nhiều kinh nghiệm bị bắt quả tang, chợt nghĩ ra một cách.

Có một cách thứ hai để hỏi số nguyên tố $n$ về $a$. Theo tiêu chuẩn Euler, lũy thừa $a^{\frac{n-1}2}$ dừng ở $1$ hoặc $-1$, và đó chính là dấu cần tìm. Lũy thừa này cũng tính nhanh được, bằng cách bình phương liên tiếp. Nếu $n$ nguyên tố, cầu thang và lũy thừa phải cho cùng một kết quả. Vậy nếu chúng khác nhau thì $n$ không nguyên tố! Ta thử với $15$, khi đó $\frac{n-1}2=7$ và $-1$ là vị trí $14$.

| $a$ | Ký hiệu theo cầu thang | $a^7$ dừng ở | |
|:---:|:---:|:---:|:---|
| 2 | $1$ | 8 | bắt được |
| 4 | $1$ | 4 | bắt được |
| 7 | $-1$ | 13 | bắt được |
| 14 | $-1$ | 14 | để lọt |

Lấy số $893$. Ký hiệu của $2$ là $-1$, vì $893=8\cdot111+5$. Nếu $893$ nguyên tố thì $2^{446}$ phải dừng ở $-1$, tức là ở vị trí $892$. Nhưng nó lại dừng ở $747$. Vậy $893$ không nguyên tố, và ta biết điều đó mà chẳng biết một thừa số nào. Hỏi một lần có thể để lọt, như $14$ cho thấy. Nhưng nếu $n$ không nguyên tố thì ít nhất một nửa các số không có ước chung với $n$ sẽ bắt được nó. Điều này ta tạm tin, chứng minh để dành cho một chương sau. Ai hỏi hai mươi số chọn ngẫu nhiên thì trong một triệu lần, trung bình để lọt nhiều nhất một lần.

![Hình 5. Hai cách hỏi 893 về số 2. Với số nguyên tố, hai cách phải giống nhau.](figs/05-vi.svg)

Vậy bao nhiêu tiếng "có" là giả? Nếu $n$ là tích của hai số nguyên tố lẻ khác nhau, giáo sư Abel nói, thì cứ hai tiếng "có" lại có một tiếng giả. Ai biết hai số nguyên tố ấy thì phân biệt được "có" thật với "có" giả. Với những người khác, cho đến năm nay, 2026, chưa ai công bố được cách nào nhanh, và có những loại mật mã dựa vào chính điều đó.

![Hình 6. 828 số không có ước chung với 893 = 19 nhân 47. Ký hiệu không phân biệt được hai ô màu xanh.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Con đường đã đi.](figs/07-vi.svg)

::: {.verse}
**Lật ngược rồi rút gọn**

| Lật ngược rồi rút gọn,
|   bỏ số hai sang bên.
| Chẳng cần tìm thừa số
|   mà câu đáp có liền.
|
| Đáp "không" là không thật,
|   hỏi lại cũng bằng thừa.
| Đáp "có" thì khoan đã:
|   chưa chắc đâu, xin thưa.
:::

Oliver đưa cho Alice cái cuống với mấy hạt lê, cậu chỉ còn lại có thế, và cô đem gieo. Khoảng bảy năm nữa, ông Pirrakarr nói, khi ấy có thể bàn lại chuyện quả lê.

Rồi ông nhắc đến một chuyện khác. Mấy hôm nay ta toàn lấy một mặt đồng hồ mà hỏi về nhiều số. Nghe nói bên đồi kia, ở phía sau, có một cái cửa làm ngược lại. Trên cửa chỉ ghi độc một công thức, $n^2+1$, và đủ loại số nguyên tố tìm đến. Nhưng có những số nguyên tố chưa ai thấy đến bao giờ. Những số nào thì đến, và ai đuổi các số kia đi?

## Bí mật toán học

> **Ký hiệu Jacobi:** cho $n=p_1p_2\cdots p_r$ là số nguyên dương lẻ, đã tách ra thừa số nguyên tố. Với số nguyên $a$,
> $$\left(\frac an\right)=\left(\frac a{p_1}\right)\left(\frac a{p_2}\right)\cdots\left(\frac a{p_r}\right).$$
> Nó bằng $0$ nếu $a$ và $n$ có ước chung lớn hơn $1$, còn lại thì bằng $1$ hoặc $-1$.
>
> **Nó nói gì:** nếu $\left(\frac an\right)=-1$ thì $a$ không phải là số chính phương modulo $n$. Nếu nó bằng $1$ mà $n$ không nguyên tố thì $a$ có thể là số chính phương, cũng có thể không.
>
> **Vẫn luật ấy:** với hai số nguyên dương lẻ $m$ và $n$ nguyên tố cùng nhau,
> $$\begin{gathered}\left(\frac mn\right)\left(\frac nm\right)=(-1)^{\frac{m-1}2\cdot\frac{n-1}2},\\ \left(\frac{-1}n\right)=(-1)^{\frac{n-1}2},\qquad\left(\frac2n\right)=(-1)^{\frac{n^2-1}8}.\end{gathered}$$

Các số nguyên tố $p_1,\dots,p_r$ không cần khác nhau: với $n=9$ thì số $3$ được hỏi hai lần. Mỗi ký hiệu ở vế phải bằng $1$ nếu $a$ là số chính phương trên mặt đồng hồ của số nguyên tố ấy, bằng $-1$ nếu không phải. Đây không phải là phân số. Số mũ $\frac{n^2-1}8$ chẵn nếu $n$ chia cho $8$ dư $1$ hoặc $7$, lẻ nếu dư $3$ hoặc $5$. Với $n=7$ nó bằng $6$, với $n=3$ nó bằng $1$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nhân các câu trả lời | Quả lê của Oliver | Làm ra một ký hiệu cho số không nguyên tố |
| "Không" là chắc chắn | Một bên nói "không" là đủ | Cho phép ta tin $-1$ |
| "Có" chỉ là "có lẽ" | $2$ và $8$ trên mặt đồng hồ 15 vạch | Nhắc ta cẩn thận với $1$ |
| Các số dư $3$ khử nhau từng đôi | $77$ và $15$ đổi dấu hai lần | Giữ được luật mà không cần số nguyên tố |
| Bỏ thừa số $2$, lật ngược, rút gọn | Cầu thang từ $9907$ xuống $8$ | Tìm ký hiệu thật nhanh |
| Hai cách hỏi | $747$ thay vì $892$ | Cho biết một số không nguyên tố |

## Thử nghĩ xem

1. Tìm $\left(\frac{21}{55}\right)$ bằng cầu thang, không tách số nào ra, chỉ được bỏ thừa số $2$. $21$ có là số chính phương trên mặt đồng hồ $55$ vạch không?
2. $5$ có là số chính phương trên mặt đồng hồ $21$ vạch không? Ký hiệu nói gì, còn $3$ và $7$ nói gì?
3. Với $n=9$, ký hiệu bằng $1$ cho mọi $a$ nguyên tố cùng nhau với $9$. Vì sao? Trong các số ấy, số nào là số chính phương trên mặt $9$ vạch?

::: {.answers}
**Lời giải.** 1. $21$ chia cho $4$ dư $1$ nên lật ngược mà dấu giữ nguyên: $55$ dừng ở $13$, ta có $\left(\frac{13}{21}\right)$. Lật ngược lần nữa: $21$ dừng ở $8$, ta có $\left(\frac8{13}\right)$. Vì $13$ chia cho $8$ dư $5$ nên dấu đổi ba lần. Ký hiệu bằng $-1$, mà tiếng "không" thì chắc chắn. 2. Ký hiệu bằng $1$. Nhưng trên mặt $3$ vạch, $5$ dừng ở $2$, không phải là số chính phương, còn trên mặt $7$ vạch, các số chính phương là $1$, $2$ và $4$. Cả hai đều nói không, vậy $5$ không phải là số chính phương trên mặt $21$ vạch. 3. Số nguyên tố $3$ được hỏi hai lần và trả lời hai lần như nhau, mà một dấu nhân với chính nó thì bằng $1$. Các số chính phương chỉ có $1$, $4$ và $7$. Như vậy $2$, $5$ và $8$ nhận được tiếng "có" giả.
:::

## Ghi chú lịch sử

**Nhẹ cả người.** Carl Gustav Jacob Jacobi đưa ra ký hiệu này trong một bài viết mùa thu năm 1837. Trước đó Gauss đã biết rằng có thể tính dấu bằng một chuỗi phép chia. Jacobi nhận xét rằng cách ấy chẳng cần đến số nguyên tố: chỉ cần hai số nguyên tố cùng nhau là vẫn dùng được. Ông còn đặt những ký hiệu tương tự cho lập phương và lũy thừa bậc bốn, và viết rằng dùng các ký hiệu mở rộng như vậy, "quen tay một chút là thấy nhẹ hẳn người". Đấy là nói với người cầm bút. Một chiếc máy tính hỏi về số có ba trăm chữ số cũng được nhẹ đúng phần việc ấy: không phải tách số đó ra.

*Nguồn: E. Bach và B. Sandlund, "On Euclidean Methods for Cubic and Quartic Jacobi Symbols", arXiv 1807.07719, 2018, mục 3, trong đó có trích bài viết năm 1837 của Jacobi.*
