---
title: Sợi dây cho những thứ có tên
form: 2
quote: "Áo này là của tôi. Đọc được dòng này là bạn đứng gần quá rồi đấy."
by: "Khâu trong cổ áo của một thủy thủ trên phà"
---

Chiều tối thứ Sáu có bốn người đứng ngoài sân, và ai cũng đang mặc áo của người khác.

Đó là thủy thủ đoàn của chiếc phà: Ada, Ben, Cora và Dirk. Cạnh cửa nhà giặt có bốn cái móc của họ, trên mỗi móc ghi một cái tên. Đầu giờ chiều Oliver đã treo bốn chiếc áo sạch vào đó. Hôm thứ Tư cậu đã học rằng áo nào cũng như áo nào, nên cậu không nhìn vào cổ áo. Mỗi người lấy áo ở móc của mình, và bây giờ tay áo của Ada dài đến đầu gối, còn Ben thì không giơ nổi hai cánh tay.

![Hình 1. Bốn cái móc và bốn chiếc áo. Trên mỗi móc là tên một người, trên mỗi áo là chữ cái đầu của cái tên khâu trong cổ áo.](figs/01-vi.svg)

"Bốn chiếc mà không chiếc nào ở đúng móc của nó," Oliver nói. "Rủi thật!"

Giáo sư Abel hỏi rủi đến mức nào. Có $24$ thứ tự treo bốn chiếc áo lên bốn cái móc. Trong bao nhiêu thứ tự thì không chiếc áo nào ở đúng móc của nó? Oliver đoán là một nửa, tức là $12$. Alice thì nghĩ sai cùng lúc cả bốn chỗ là khó lắm, nên chắc chỉ có một hai thứ tự thôi. Sợi dây phơi đếm được những chuyện như thế. Nhưng cho đến nay, trên dây chưa có thứ gì mang tên.

## Hai chiếc áo trên hai cây sào

Alice bắt đầu với ít áo hơn. Trên gác phơi có một cây sào bên trái và một cây sào bên phải, và cô chỉ lấy áo của Ada với áo của Ben. Thứ tự trên mỗi sào được tính đến. Có bao nhiêu cách treo?

Trên một sào, $n$ chiếc áo có tên treo được theo $n!$ thứ tự: $1,1,2,6,\dots$ Oliver nghĩ hai sào là tích của hai dây, như hôm thứ Hai. Vậy kẹp số $2$ nhận $1\cdot2+1\cdot1+2\cdot1=5$. Alice vẽ hết mọi cách, và có sáu cách.

![Hình 2. Sáu cách treo áo của Ada (A) và áo của Ben (B) lên hai cây sào.](figs/02-vi.svg)

Lỗi nằm ở số hạng giữa. Phép nhân bảo rằng một áo bên trái và một áo bên phải thì có $1\cdot1$ cách, và với những chiếc áo giống hệt nhau thì đúng thế. Bây giờ còn phải hỏi ai ở bên trái, và có hai câu trả lời. Nói chung, nếu $k$ trong $n$ chiếc áo treo bên trái thì trước hết phải chọn đó là những chiếc nào. Theo Chương 2, có $\binom nk$ cách chọn.

| Số áo trái, phải | Cách chọn tên | Thứ tự bên trái | Thứ tự bên phải | Số cách |
|---|---:|---:|---:|---:|
| 0; 2 | 1 | 1 | 2 | 2 |
| 1; 1 | 2 | 1 | 1 | 2 |
| 2; 0 | 1 | 2 | 1 | 2 |

Vậy nếu có $a_k$ cách xếp $k$ thứ có tên ở bên trái, và $b_k$ cách xếp $k$ thứ có tên ở bên phải, thì số cách xếp $n$ thứ vào cả hai bên là

$$c_n=\binom n0a_0b_n+\binom n1a_1b_{n-1}+\cdots+\binom nna_nb_0.$$

## Chia tấm thẻ

Phép nhân cũ không có các thừa số mới này. Chẳng lẽ bà thợ giặt phải học một phép nhân khác? Hãy xem trong mỗi thừa số ấy có gì:

$$\binom nk=\frac{n!}{k!\,(n-k)!}.$$

Vậy có một phép chia cho $k!$, và ta lấy $a_k$ chia cho nó. Lại có một phép chia cho $(n-k)!$, và ta lấy $b_{n-k}$ chia cho nó. Còn $n!$ thì số hạng nào cũng có, nên ta chia cả hai vế cho $n!$. Khi ấy

$$\frac{c_n}{n!}=\frac{a_0}{0!}\cdot\frac{b_n}{n!}+\frac{a_1}{1!}\cdot\frac{b_{n-1}}{(n-1)!}+\cdots+\frac{a_n}{n!}\cdot\frac{b_0}{0!},$$

và đây chính là phép nhân hôm thứ Hai, không có hệ số nhị thức nào. Vậy phép nhân cứ để nguyên. Chỉ phải đổi các tấm thẻ: ở kẹp số $n$ ta treo số đếm chia cho $n!$. Sợi dây

$$a_0+a_1x+a_2\frac{x^2}{2!}+a_3\frac{x^3}{3!}+\cdots$$

gọi là **hàm sinh mũ** của các số $a_0,a_1,a_2,\dots$ Ai muốn lấy lại số đếm thì cầm tấm thẻ ở kẹp số $n$ nhân với $n!$.

Với một sào, các số đếm là $1,1,2,6,24$, chia xong thì đều bằng $1$. Đó là dây toàn số một, $\frac1{1-x}$. Với hai sào thì được $\frac1{(1-x)^2}$, có các thẻ $1,2,3,4,\dots$ Ở kẹp số $2$ có số $3$, và $3\cdot2!=6$. Sáu cách đây rồi.

Vậy có hai loại dây, và phải nhìn vào các món đồ mới biết cần loại nào. Nếu chúng giống hệt nhau, như áo của đội hợp xướng hay những đồng xu cùng loại, thì ta treo thẳng số đếm lên dây. Nếu chúng có tên, và phải chọn món nào vào nhóm nào, thì ta chia mỗi số đếm cho $n!$ trước đã.

![Hình 3. Một sào. Mỗi số đếm được chia cho n!, và dây toàn số một hiện ra.](figs/03-vi.svg)

::: {.verse}
**Hai cổ áo**

| Hai áo giống hệt nhau,
| Mỗi bên treo một chiếc:
| Chỉ có một cách thôi,
| Đổi chỗ chẳng ai biết.
|
| Khâu tên vào cổ áo,
| Đổi chỗ là khác ngay.
| Phải chọn ai bên ấy,
| Ai treo ở bên này.
|
| Hoặc chia trước từng thẻ
| Cho giai thừa là xong:
| Nhân như hôm thứ Hai,
| Khỏi chọn tên mất công.
:::

## Sợi dây của cái giỏ

Trong giỏ thì không có thứ tự. $n$ chiếc áo có tên nằm trong một cái giỏ theo đúng một cách: tất cả cùng nằm đó. Vậy số đếm nào cũng là $1$, và các thẻ là $1,1,\frac12,\frac16,\frac1{24},\dots$ Dây này hay gặp đến nỗi nó có chữ cái riêng:

$$E(x)=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots$$

Vậy $E\cdot E$ đếm cái gì? Nó đếm các cách bỏ $n$ chiếc áo có tên vào một giỏ đỏ và một giỏ xanh. Mỗi chiếc vào một trong hai giỏ, nên có $2^n$ cách. Các thẻ là $\frac{2^n}{n!}$, và đó là dây $E$ với $2x$ thay vào chỗ của $x$.

![Hình 4. Dây của một giỏ, và tích của nó với chính nó. Ở kẹp số 3 của tích có 1/6 + 1/2 + 1/2 + 1/6 = 4/3. Dòng cuối là các thẻ nhân với n!.](figs/04-vi.svg)

Nếu có $a$ giỏ đỏ và $b$ giỏ xanh thì mỗi chiếc áo có $a+b$ chỗ. Vậy $E(ax)\cdot E(bx)=E((a+b)x)$. Nói riêng, $E\cdot E\cdot E=E(3x)$.

Alice còn tìm nghịch đảo của $E$. Cứ cách một thẻ cô lại thêm một dấu trừ, $1,-1,\frac12,-\frac16,\dots$, và gọi dây ấy là $E(-x)$. Rồi cô nhân nó với $E$. Kẹp số $1$ có $1-1=0$, kẹp số $2$ có $\frac12-1+\frac12=0$, kẹp số $3$ có $\frac16-\frac12+\frac12-\frac16=0$. Ở mỗi kẹp số $n\ge1$, tấm thẻ nhân với $n!$ là $\binom n0-\binom n1+\binom n2-\cdots$. Theo định lý nhị thức của Chương 2, số này bằng $(1-1)^n$, tức là bằng $0$. Chỉ còn lại số $1$ ở kẹp số $0$:

$$E(x)\cdot E(-x)=1.$$

Ada đòi giỏ nào cũng phải có áo. Khi ấy ta bỏ số $1$ ở kẹp số $0$ của mỗi dây rồi nhân $E-1$ với chính nó. Với ba giỏ, ta mở ngoặc, $(E-1)^3=E^3-3E^2+3E-1$, và đó là $E(3x)-3E(2x)+3E(x)-1$. Vậy bỏ bốn chiếc áo vào ba giỏ mà không giỏ nào trống thì có $3^4-3\cdot2^4+3=36$ cách.

## Những cái móc

Bây giờ đến bốn chiếc áo với bốn cái móc. Alice viết ra cả sáu thứ tự của ba chiếc áo, rồi xếp chúng theo số áo ở đúng móc của mình.

![Hình 5. Sáu thứ tự của ba chiếc áo. Những chiếc ở đúng móc của mình được tô màu.](figs/05-vi.svg)

Mỗi thứ tự chia các chiếc áo thành hai nhóm. Một số chiếc ở đúng móc, những chiếc còn lại đều ở sai móc. Gọi $W_n$ là số thứ tự của $n$ chiếc áo mà không chiếc nào ở đúng móc của nó. Các nhà toán học gọi mỗi thứ tự như thế là một **hoán vị không có điểm cố định**. Khi không có chiếc áo nào, ta đặt $W_0=1$: chẳng ai có gì để kêu.

Nếu có $k$ chiếc đúng móc thì có $\binom nk$ cách chọn những chiếc ấy. Chúng chỉ treo được theo một cách, còn $n-k$ chiếc kia treo được theo $W_{n-k}$ cách. Với ba chiếc áo ta được

$$1\cdot W_3+3\cdot W_2+3\cdot W_1+1\cdot W_0=2+3+0+1=6.$$

Đây là tích của hai dây cho những thứ có tên. Nhóm áo đúng móc giống như một cái giỏ, nên dây của nó là $E$. Gọi $W$ là dây của nhóm sai móc, với các thẻ $\frac{W_n}{n!}$. Nhân lại thì được mọi thứ tự, tức là dây toàn số một:

$$E\cdot W=\frac1{1-x}.$$

Ta muốn tìm $W$. Vậy nhân cả hai vế với $E(-x)$, vì $E(-x)\cdot E=1$:

$$W=\frac{E(-x)}{1-x}.$$

Chia cho $1-x$ nghĩa là lấy tổng dồn, ta biết điều này từ hôm thứ Hai. Các thẻ của $E(-x)$ là $1,-1,\frac12,-\frac16,\frac1{24}$. Alice cộng dồn chúng từ phía cửa sổ ra ngoài, và cuối cùng nhân mỗi tổng với $n!$.

![Hình 6. Từ trên xuống: E(−x), các tổng dồn của nó, và các tổng ấy nhân với n!.](figs/06-vi.svg)

Ở kẹp số $4$ có $\frac38$, và $\frac38\cdot24=9$. Vậy trong $24$ thứ tự có $9$ thứ tự mà không chiếc áo nào ở đúng móc của nó. Cả hai người đều đoán trượt.

![Hình 7. Chín thứ tự của bốn chiếc áo mà không chiếc nào ở đúng móc của nó.](figs/07-vi.svg)

## Thêm áo, thêm móc

Mỗi tổng dồn bằng tổng đứng trước nó cộng với tấm thẻ kế tiếp của $E(-x)$:

$$\frac{W_n}{n!}=\frac{W_{n-1}}{(n-1)!}+\frac{(-1)^n}{n!}.$$

Nhân cả hai vế với $n!$ và nhớ rằng $n!=n\cdot(n-1)!$. Các phân số mất hết, và còn lại một quy tắc ngắn cho số đếm:

$$W_n=n\,W_{n-1}+(-1)^n.$$

Từ $9$ ta được $5\cdot9-1=44$, và từ $44$ ta được $6\cdot44+1=265$.

| Số áo | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Mọi thứ tự | 1 | 2 | 6 | 24 | 120 | 720 |
| Không chiếc nào đúng móc | 0 | 1 | 2 | 9 | 44 | 265 |
| Tỉ lệ | 0 | 0,5 | 0,333 | 0,375 | 0,367 | 0,368 |

Từ bốn chiếc áo trở đi, tỉ lệ này gần như đứng yên. Với mười chiếc, nó là $1\,334\,961$ trên $3\,628\,800$, lại vẫn là $0{,}368$. Bạn sẽ gặp con số này khi mười người bạn bốc thăm xem ai tặng quà cho ai, mỗi tên có một lá thăm. Trong $100$ lần bốc thì khoảng $37$ lần không ai bốc phải tên mình. Khoảng $63$ lần còn lại thì phải bỏ hết thăm vào mũ và làm lại.

## Con đường đã đi

![Hình 8. Từ hai cây sào đến bốn cái móc.](figs/08-vi.svg)

Vậy là cũng không rủi lắm. Bốn người cởi áo ra, đứng thành vòng tròn, rồi ai cũng đưa chiếc áo trong tay cho người bên trái. Chỉ một lượt là xong. Oliver đứng giữ kẹp cho họ, rồi viết một bài thơ để khâu vào cổ áo của chính cậu:

::: {.verse}
**Bốn cái móc**

| Áo đúng móc, áo sai,
| Hai nhóm đứng bên nhau.
| Đem hai dây nhân lại,
| Đủ mọi cách trước sau.
|
| Dây E thì đổi dấu,
| Cứ một thẻ lại thay.
| Rồi cộng dồn từng kẹp
| Từ cửa sổ dọc dây.
|
| Kẹp bốn: ba phần tám.
| Nhân hai mươi bốn vào,
| Được chín cách treo áo
| Mà chẳng đúng chiếc nào.
:::

Chỉ còn một điều trong bảng cuối làm Alice không yên. Tỉ lệ cứ lên rồi xuống, nhưng mỗi lần một ít hơn, như thể nó muốn đi tới một con số nào đó. Trên dây có vô số tấm thẻ, $1,-1,\frac12,-\frac16$ và cứ thế tiếp. Có được cộng tất cả chúng lại không?

## Bí mật toán học

> **Hàm sinh mũ** của các số $a_0,a_1,a_2,\dots$: sợi dây $\displaystyle\sum_{n\ge0}a_n\frac{x^n}{n!}$.
>
> **Tích:** nếu hai dây như thế ứng với $a_n$ và $b_n$ thì tích của chúng ứng với $\displaystyle c_n=\sum_{k=0}^n\binom nka_kb_{n-k}$. Nó đếm số cách chia $n$ thứ có tên thành hai nhóm rồi sắp xếp từng nhóm.
>
> **Dây $E$:** $\displaystyle E(x)=\sum_{n\ge0}\frac{x^n}{n!}$ có $E(ax)\,E(bx)=E((a+b)x)$, và do đó $E(x)\,E(-x)=1$.
>
> **Hoán vị không có điểm cố định:** số $W_n$ các thứ tự của $n$ thứ mà không thứ nào ở đúng chỗ của nó có dây $\displaystyle\sum_{n\ge0}W_n\frac{x^n}{n!}=\frac{E(-x)}{1-x}$. Vậy $W_n=n!\left(1-\dfrac1{1!}+\dfrac1{2!}-\cdots+\dfrac{(-1)^n}{n!}\right)$.
>
> **Không nhóm nào trống:** số cách bỏ $n$ thứ có tên vào $k$ giỏ có tên, không giỏ nào trống, có dây $(E(x)-1)^k$.

Hãy đọc $a_n\frac{x^n}{n!}$ là "ở kẹp số $n$ có $a_n$ chia cho $n!$". Hai nhóm trong tích cũng có tên: trái và phải, hoặc đúng và sai.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chọn tên trước đã | Hai chiếc áo trên hai sào: 6 chứ không phải 5 | Thấy lúc nào phép nhân cũ đếm thiếu |
| Chia thẻ cho $n!$ | Hệ số nhị thức được chia phần cho hai dây | Giữ được phép nhân cũ |
| $\frac1{1-x}$ | Một sào: mọi thứ tự | Dây cho những thứ xếp theo thứ tự |
| $E(x)$ | Một giỏ: không có thứ tự | Dây cho "tất cả cùng nhau, một cách" |
| $E(-x)$ | Cứ cách một thẻ lại có dấu trừ | Chia cho $E$ |
| $\frac{E(-x)}{1-x}$ | Áo đúng móc và áo sai móc | Đếm hoán vị không có điểm cố định |

## Thử nghĩ xem

1. Ba chiếc áo có tên được bỏ vào một giỏ đỏ và một giỏ xanh, không giỏ nào trống. Có bao nhiêu cách? Hãy tìm bằng $(E-1)^2$.
2. Có bao nhiêu thứ tự của bốn chiếc áo mà đúng một chiếc ở đúng móc của nó?
3. Khi nào dùng dây của hôm thứ Hai, khi nào dùng dây của hôm nay: khi trả tiền bằng đồng xu, và khi xếp người ngồi vào hai hàng ghế?

::: {.answers}
**Lời giải.** 1. $(E-1)^2=E(2x)-2E(x)+1$. Ở kẹp số $3$, số đếm là $2^3-2=6$. 2. Có $4$ cách chọn chiếc áo đúng móc. Ba chiếc kia đều sai móc, có $W_3=2$ cách. Vậy có $8$ thứ tự. 3. Các đồng xu cùng loại giống hệt nhau, nên với hóa đơn ta dùng dây của hôm thứ Hai. Người thì có tên, và phải chọn ai ngồi hàng nào, nên ở đó ta dùng dây của hôm nay.
:::

## Ghi chú lịch sử

**Trò chơi mười ba.** Năm 1708, Pierre Rémond de Montmort xuất bản một cuốn sách về các trò chơi may rủi. Một bài toán trong đó bắt nguồn từ một trò chơi bài. Người chia bài xáo $52$ quân bài rồi lật từng quân. Lật quân đầu, ông ta hô "một", quân thứ hai hô "hai", và cứ thế đến "mười ba". Ông ta thắng nếu lật trúng quân có đúng giá trị vừa hô. Montmort hỏi người chia bài có thể mong được bao nhiêu, và ông bàn bài toán này với Nicolas Bernoulli. Ở một dạng đơn giản hơn, số quân bài bằng số tiếng hô, mỗi giá trị chỉ có một quân, và khi ấy nó là câu hỏi về những cái móc. Về sau Euler, Lambert và Laplace cũng viết về nó.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Montmort's Problème du Treize", MacTutor History of Mathematics.*
