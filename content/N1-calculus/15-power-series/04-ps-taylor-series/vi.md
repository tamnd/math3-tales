---
title: Đường cong và ngọn đèn của nó
form: 2
quote: "Xin làm giúp một ngọn đèn theo đường cong gửi kèm. Vết cà phê không phải là đường cong."
by: "Một đơn đặt hàng tới cùng chuyến thư sáng"
---

Đến trưa, trên bàn thợ của xưởng thừng đã có ba đơn đặt hàng. Tờ thứ nhất vẽ một con sóng. Tờ thứ hai vẽ một cái cầu trượt mãi không chạm hẳn xuống đất. Tờ thứ ba do chính giáo sư Abel mang tới. Trên đó là một thung lũng, vẽ bằng bút chì cứng đến nỗi phải đưa ra cửa sổ soi mới thấy nét.

Khách nào cũng muốn như nhau. Đèn phải chiếu lên tường đúng đường cong của họ, ở từng vạch trong vòng sáng.

## Đo ở một vạch

Cách làm đã có từ câu chuyện trước. Nếu quả thật có ngọn đèn vẽ ra một đường cong, các nhãn của đèn đo được ngay ở vạch bên dưới: độ cao là $c_0$, độ dốc là $c_1$, còn đạo hàm cấp $n$ là $n!\,c_n$. Vậy cứ lấy đường cong $f$, đo mọi đạo hàm của nó ở vạch $0$, chia mỗi số cho $n!$ tương ứng rồi treo kết quả lên các sợi bấc. Ngọn đèn làm ra như thế,

$$f(0)+f'(0)\,x+\frac{f''(0)}2\,x^2+\frac{f'''(0)}6\,x^3+\cdots,$$

được gọi là **chuỗi Taylor** của $f$ tại $0$. Nếu dừng sau sợi số $n$, ta có đa thức Taylor của một chương trước.

Nhưng hãy đọc lại cách làm ấy. Nó mở đầu bằng chữ "nếu". Cách làm này cho biết ngọn đèn phải mang những nhãn nào, nếu có một ngọn đèn như thế. Còn đèn làm xong có vẽ đúng đường cong hay không thì chưa biết. Vì vậy với mỗi đơn hàng, bác giữ đèn hỏi hai câu. Những vạch nào đọc được? Và độ cao đọc được ở đó có đúng là độ cao của đường cong không?

## Đơn thứ nhất: con sóng

Con sóng là $\sin x$. Một chương trước đã tìm các đạo hàm của nó, và chúng cứ xoay vòng: $\sin x$, rồi $\cos x$, rồi $-\sin x$, rồi $-\cos x$, rồi lại từ đầu. Vì $\sin0=0$ và $\cos0=1$, ta đo được

| Đạo hàm cấp | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Đo ở vạch 0 | 0 | 1 | 0 | −1 | 0 | 1 |
| Nhãn | $0$ | $1$ | $0$ | $-\frac16$ | $0$ | $\frac1{120}$ |

Bác giữ đèn treo các nhãn lên, và đèn cho $x-\frac{x^3}6+\frac{x^5}{120}-\cdots$. Vạch nào cũng đọc được, vì tỉ số giữa hai phần góp liền nhau tiến về $0$.

![Hình 1. Con sóng và ngọn đèn sau các sợi số 1, 3, 5, 7 và 9. Thêm một sợi bấc là bám theo con sóng được xa hơn một chút.](figs/01-vi.svg)

Nhưng đó có đúng là con sóng không? Alice bắt đầu với riêng sợi số $1$. Khi ấy đèn vẽ đường thẳng $x$, và hiệu giữa con sóng với đèn là $d=\sin x-x$. Ở vạch $0$, cả độ cao lẫn độ dốc của $d$ đều bằng $0$. Đạo hàm cấp hai của $d$ là $-\sin x$, vì đường thẳng không góp gì vào đó. Số này luôn nằm giữa $-1$ và $1$.

Bây giờ hãy đi từ vạch $0$ sang phải. Độ dốc của $d$ xuất phát từ $0$ và thay đổi với tốc độ nằm giữa $-1$ và $1$. Vậy ở vạch $x$, độ dốc ấy nằm giữa $-x$ và $x$. Bản thân $d$ cũng xuất phát từ $0$ với độ dốc như thế, nên chỉ lên hoặc xuống nhiều nhất bằng diện tích dưới đường thẳng $x$, tức là $\frac{x^2}2$. Vì vậy ở vạch $1$ đèn sai nhiều nhất $\frac12$. Thật ra đèn sai $0{,}16$.

Thêm sợi bấc thì thêm những bước như vậy. Sau sợi số $n$, con sóng và đèn khớp nhau ở vạch $0$ về độ cao và về mọi đạo hàm đến cấp $n$. Vậy $d$ và các đạo hàm ấy của $d$ đều xuất phát từ $0$. Đạo hàm cấp $n+1$ của $d$ chỉ do con sóng góp, và nằm giữa $-1$ và $1$. Khi đó ở vạch $x$, đạo hàm cấp $n$ có độ lớn không quá $x$, cấp ngay dưới không quá $\frac{x^2}2$, cấp dưới nữa không quá $\frac{x^3}6$. Sau $n+1$ bước ta về đến chính $d$, và độ lớn của $d$ không quá

$$\frac{x^{n+1}}{(n+1)!}.$$

Bên trái cũng vậy, chỉ thay $x$ bằng $|x|$. Ở vạch $3$, các con số như sau.

| Sau sợi số | Độ cao của đèn | Sai số | Nhiều nhất |
|---:|---:|---:|---:|
| 1 | 3,0000 | 2,8589 | 4,5000 |
| 3 | −1,5000 | 1,6411 | 3,3750 |
| 5 | 0,5250 | 0,3839 | 1,0125 |
| 7 | 0,0911 | 0,0500 | 0,1627 |
| 9 | 0,1453 | 0,0042 | 0,0163 |
| 11 | 0,1409 | 0,0002 | 0,0011 |

Các mức chặn tiến về $0$. Từ $\frac{3^n}{n!}$ sang số kế tiếp phải nhân với $\frac3{n+1}$, và kể từ $n=5$ thừa số ấy không quá $\frac12$. Ở vạch $100$ phải đợi lâu hơn, đến khi $n+1$ lớn hơn $200$, nhưng rồi mọi chuyện cũng diễn ra như vậy. Vậy đèn vẽ đúng con sóng, ở mọi vạch trên đường thẳng. Nhờ đèn, ta tính được sin đến bao nhiêu chữ số tùy ý mà chỉ cần nhân, chia và cộng. Đơn thứ nhất đã xong.

Lý lẽ ấy dùng được cho mọi đường cong có các đạo hàm không lớn lên quá dữ dội. Giả sử trên suốt đoạn từ vạch $0$ đến vạch $x$, đạo hàm cấp $n$ có độ lớn không quá $M\cdot K^n$, với hai số $M$ và $K$ cố định cho mọi $n$. Khi đó mức chặn là $M\frac{(K|x|)^{n+1}}{(n+1)!}$, và mức này cũng tiến về $0$. Với con sóng thì $M=K=1$.

## Đơn thứ hai: cái cầu trượt

Cầu trượt là đường cong $\frac1x$. Ở vạch $0$ chẳng có gì để đo, vì đường cong đứt ở đó. Bác giữ đèn bèn treo ngọn đèn này trên vạch $1$. Khi ấy các sợi bấc tính theo khoảng cách $x-1$, và ta đo ở vạch $1$. Các đạo hàm tại đó là $1,-1,2,-6,24,\ldots$, cấp $n$ là $(-1)^n\,n!$. Chia cho $n!$ thì được các nhãn $1,-1,1,-1,\ldots$, và đèn cho

$$1-(x-1)+(x-1)^2-(x-1)^3+\cdots$$

Các đạo hàm này lớn lên như $n!$, nhanh hơn mọi $M\cdot K^n$, nên lý lẽ dùng cho con sóng không giúp được gì. Nhưng tổng này thì ta biết. Đây là chuỗi hình học, phần góp sau bằng phần góp trước nhân với $-(x-1)$. Nếu $|x-1|<1$, tổng là $\frac1{1+(x-1)}=\frac1x$. Vậy đèn vẽ đúng cầu trượt, ở giữa vạch $0$ và vạch $2$. Qua khỏi vạch $2$, cầu trượt còn kéo dài, còn đèn thì tối.

![Hình 2. Cầu trượt 1/x và ngọn đèn treo trên vạch 1. Hai nét mảnh là đèn sau sợi số 7 và sau sợi số 8. Giữa 0 và 2 chúng tiến sát đường cong. Sau vạch 2 chúng bay đi mất.](figs/02-vi.svg)

Người khách vừa ý, vì phòng nhà ông cũng ngắn. Còn Alice ghi lại rằng không phải lúc nào cũng cần đo. Trên một vạch cho trước, mỗi đường cong có nhiều nhất một chuỗi lũy thừa. Vậy nếu tìm được một chuỗi như thế bằng cách khác, đó chính là chuỗi Taylor.

## Đơn thứ ba: thung lũng

"Đường cong của tôi là một thung lũng," giáo sư Abel nói. "Xin mời đo ở vạch $0$." Trên tờ giấy của ông ghi

$$g(x)=e^{-1/x^2}\quad\text{khi }x\neq0,\qquad g(0)=0.$$

Ở đây $e$ là số $2{,}718$ của một chương trước, và $e^{-1/x^2}$ là $1$ chia cho $e^{1/x^2}$. Ở vạch $1$, đó là $\frac1e$, khoảng $0{,}37$. Ở vạch $\frac12$ ta có $\frac1{x^2}=4$, và độ cao là $\frac1{e^4}$, chỉ còn $0{,}018$. Càng gần vạch $0$ thì $\frac1{x^2}$ càng lớn, và thung lũng càng thấp. Ra thật xa, thung lũng lên gần tới $1$ gang.

| Vạch | 2 | 1 | 0,5 | 0,3 | 0,2 | 0,1 |
|---|---:|---:|---:|---:|---:|---:|
| Độ cao | 0,78 | 0,37 | 0,018 | 0,000015 | $1{,}4\cdot10^{-11}$ | $3{,}7\cdot10^{-44}$ |

Ở vạch $0{,}1$, sau dấu phẩy có tới $43$ chữ số $0$ rồi mới đến một chữ số khác. Phần góp $x^{10}$ của một sợi bấc ở đó là $10^{-10}$, chỉ có $9$ chữ số $0$, nên cao hơn thung lũng rất nhiều. Với sợi bấc nào cũng thế, miễn là đến đủ gần vạch $0$: ở đó thung lũng nằm thấp hơn lũy thừa $x^n$.

![Hình 3. Mặt sàn từ vạch 0 đến vạch 0,5, chiều cao được phóng to nhiều lần. Gần vạch 0, thung lũng nằm dưới cả ba lũy thừa.](figs/03-vi.svg)

Vậy ở vạch $0$ ta đo được gì? Độ cao là $0$. Độ dốc là $0$. Độ dốc của độ dốc là $0$. Một chương trước đã tính mọi đạo hàm của đường cong này tại $0$, và cấp nào cũng bằng $0$. (Ở đây ta tạm tin kết quả ấy. Nhìn các độ cao trong bảng thì cũng dễ tin.) Do đó các nhãn là

$$0,\;0,\;0,\;0,\;\ldots$$

Bác giữ đèn treo số không lên tất cả các sợi bấc. Trong đời bác chưa làm ngọn đèn nào ít tốn dầu đến thế. Rồi bác thắp đèn, và ở vạch nào chấm sáng cũng nằm ở độ cao $0$. Vạch nào cũng đọc được, vòng sáng không có mép. Nhưng đèn chỉ vẽ một đường nằm ngang. Thung lũng thì dốc lên ở hai bên, và đèn chỉ khớp với thung lũng ở vạch $0$, không khớp ở vạch nào khác.

![Hình 4. Thung lũng và ngọn đèn của nó. Đèn cho một đường nằm ngang ở độ cao 0. Giữa −0,4 và 0,4, thung lũng thấp đến nỗi bút chì không vẽ tách ra được, như bảng cho thấy. Hai bên chỉ chạm nhau ở vạch 0.](figs/04-vi.svg)

::: {.verse}
**Ngọn đèn toàn số không**

| Cao không, dốc cũng là không,
| Đạo hàm đủ cấp, một dòng số không.
| Thắp lên, chỉ thấy sàn phòng,
| Vệt đèn nằm phẳng, chẳng mong lên đồi.
| Hai bên thung dốc lên rồi,
| Gặp đèn ở vạch không thôi, một lần.
:::

## Hai đường cong, một dãy nhãn

Có ai tính sai không? Không ai cả. Giáo sư đặt tờ giấy của mình lên tờ thứ nhất rồi vẽ đường cong thứ ba: con sóng cộng với thung lũng, $\sin x+g(x)$. Ở vạch $2$, đường này cao hơn con sóng quá ba phần tư gang. Nhưng ở vạch $0$, thung lũng không thêm gì, cả vào độ cao lẫn vào bất cứ đạo hàm nào. Cho nên hai đường cong cho cùng số đo ở vạch $0$, cùng các nhãn, và cùng một ngọn đèn.

![Hình 5. Con sóng, và con sóng cộng thung lũng. Ở vạch 0 mọi đạo hàm của chúng khớp nhau, nên cả hai dẫn tới cùng một ngọn đèn. Đèn ấy vẽ đường thấp hơn.](figs/05-vi.svg)

Một ngọn đèn không thể vẽ cả hai đường, và ta đã biết đèn này vẽ con sóng. Vậy biết mọi đạo hàm tại một vạch, dù là vô số số đo, vẫn chưa đủ để biết đường cong ở ngay bên cạnh. Câu chuyện trước nói rằng hai *ngọn đèn* vẽ cùng một đường cong thì có cùng các nhãn. Câu chuyện ấy không nói rằng hai *đường cong* có cùng các nhãn thì bằng nhau.

Lý lẽ dùng cho con sóng gãy ở chỗ nào? Với thung lũng, hiệu giữa đường cong và ngọn đèn là cả thung lũng, thắp thêm sợi nào cũng vẫn thế. Hiệu ấy không nhỏ đi. Nếu quanh vạch $0$ các đạo hàm của thung lũng nằm dưới một mức $M\cdot K^n$ nào đó, thì hiệu ấy đã phải nhỏ dần như với con sóng. Vậy không có mức nào như thế, tuy ngay tại vạch $0$ mọi đạo hàm đều là $0$. Muốn có mức chặn, phải biết các đạo hàm trên suốt đoạn từ vạch $0$ đến vạch $x$.

Nếu ở gần một vạch, đường cong đúng là do ngọn đèn treo trên vạch ấy vẽ ra, ta nói tại đó đường cong là một hàm **giải tích**. Bác giữ đèn nay có một tờ bảng treo cho khách xem.

| Đường cong | Các nhãn, đo tại | Đèn vẽ đúng đường cong |
|---|---|---|
| $\sin x$ | vạch $0$: $0,1,0,-\frac16,\ldots$ | ở mọi vạch |
| một đa thức | vạch $0$: chính các hệ số của nó | ở mọi vạch, chỉ cần hữu hạn sợi bấc |
| $\frac1x$ | vạch $1$: $1,-1,1,-1,\ldots$ | giữa $0$ và $2$ |
| $\frac1{1+x^2}$ | vạch $0$: $1,0,-1,0,1,\ldots$ | giữa $-1$ và $1$ |
| thung lũng | vạch $0$: $0,0,0,0,\ldots$ | chỉ ở vạch $0$ |

## Con đường đã đi

![Hình 6. Các nhãn lấy từ một vạch. Còn đèn có vẽ đúng đường cong hay không là một câu hỏi riêng, và có ba câu trả lời.](figs/06-vi.svg)

Giáo sư trả tiền mà không phàn nàn gì, rồi mang đèn về. Lúc dọn bàn, mọi người thấy dưới tờ thứ ba còn một mẩu giấy nhỏ. Trên đó không có đường cong nào, chỉ có một dòng đặt hàng: "Xin một ngọn đèn cho $(1+x)^{\frac12}$." Oliver biết nhân $1+x$ với chính nó hai lần, ba lần. Nhưng nửa lần thì làm thế nào?

## Bí mật toán học

> Cho $f$ có đạo hàm mọi cấp ở gần $a$. Chuỗi Taylor của $f$ tại $a$ là
>
> $$\sum_{n\ge0}\frac{f^{(n)}(a)}{n!}\,(x-a)^n.$$
>
> Giả sử $r>0$ và có hai số $M$ và $K$ sao cho $|f^{(n)}(x)|\le M K^n$ với mọi $n$ và mọi $x$ thỏa mãn $|x-a|<r$. Khi đó chuỗi hội tụ về $f(x)$ với mọi $x$ như thế. Thiếu một điều kiện như thế, chuỗi có thể hội tụ về một hàm khác.

$f^{(n)}(a)$ là đạo hàm cấp $n$ tại vạch $a$, với $f^{(0)}=f$. Khi $a=0$, chuỗi còn gọi là **chuỗi Maclaurin**. Tổng đến $n$ là đa thức Taylor. Hiệu giữa $f$ và đa thức ấy là phần dư Taylor, có độ lớn không quá $\frac{M(K|x-a|)^{n+1}}{(n+1)!}$. Điều kiện này đủ chứ không cần: $\frac1x$ ở gần $1$ không thỏa mãn. $f$ là giải tích tại $a$ nếu chuỗi Taylor của nó tại đó hội tụ về $f$ trên một khoảng nào đó quanh $a$. Với $\sin$, $\cos$ và $e^x$, chuỗi hội tụ về chính hàm số ở khắp nơi. Mọi đạo hàm của $e^x$ là $e^x$, nên trên $-r<x<r$ ta lấy $M=e^r$ và $K=1$. Hàm $e^{-1/x^2}$, lấy giá trị $0$ tại $0$, có đạo hàm mọi cấp, nhưng không giải tích tại $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuỗi Taylor | Đo ở một vạch, chia cho $n!$, treo nhãn lên | Tính một đường cong chỉ bằng phép cộng và phép nhân |
| Hai câu hỏi | Đọc được không? Có đúng không? | Thử đèn trước khi tin |
| Mức chặn cho phần dư | Xuất phát từ $0$, đi từ đạo hàm cấp $n+1$ ngược về độ cao, mỗi bước lấy một lần diện tích | Chứng minh đèn vẽ đúng |
| Một vạch khác | Cầu trượt được đo ở vạch $1$ | Đến chỗ đường cong lành lặn |
| Thung lũng phẳng | Ngọn đèn toàn số không cho ra mặt sàn | Nhớ rằng đứng ở một vạch thì chưa biết cả đường cong |
| Hàm giải tích | Gần vạch ấy, đường cong và đèn khớp nhau | Biết khi nào được tính bằng ngọn đèn |

## Thử nghĩ xem

1. Hãy tìm chuỗi Taylor của $\frac1{2-x}$ tại $0$ mà không đo một đạo hàm nào. Chuỗi vẽ đúng đường cong giữa hai vạch nào?
2. Hãy làm một ngọn đèn trên vạch $1$ cho đường cong $x^3$. Có bao nhiêu sợi bấc cháy?
3. Ngọn đồi thoai thoải $\frac1{1+x^2}$ có ngọn đèn $1-x^2+x^4-\cdots$. Đạo hàm cấp $10$ của ngọn đồi ở vạch $0$ là bao nhiêu?

::: {.answers}
**Lời giải.** 1. $\frac1{2-x}=\frac12\cdot\frac1{1-x/2}=\frac12+\frac x4+\frac{x^2}8+\cdots$, giữa $-2$ và $2$. Đó là chuỗi Taylor, vì đường cong này chỉ có một chuỗi lũy thừa. 2. Ở vạch $1$, độ cao là $1$, các đạo hàm là $3,6,6$, sau đó là $0$. Vậy $x^3=1+3(x-1)+3(x-1)^2+(x-1)^3$, có bốn sợi bấc cháy. 3. Nhãn của sợi số $10$ là $-1$, nên đạo hàm là $-10!=-3\,628\,800$.
:::

## Ghi chú lịch sử

**Ở mặt sau một lá thư.** Ngày 15 tháng 2 năm 1671, James Gregory viết cho John Collins về loại chuỗi này. Những ghi chép của ông khi tìm ra nó vẫn còn. Ông viết chúng vào mặt sau một lá thư mà một người bán sách ở Edinburgh gửi cho ông ngày 30 tháng 1. Khi Collins trả lời rằng Newton cũng tìm được điều tương tự, Gregory quyết định chờ Newton công bố trước. Brook Taylor công bố chuỗi này năm 1715. Ông viết rằng ý tưởng đến từ một câu nhận xét của John Machin ở quán cà phê Child. Mãi đến năm 1785 người ta mới gọi nó là chuỗi Taylor.

*Nguồn: "James Gregory" và "Brook Taylor", MacTutor, Đại học St Andrews.*

**Đường cong phẳng của Cauchy.** Vào thời các nhà toán học còn tranh cãi hàm số là gì, người ta dựng ra nhiều ví dụ kỳ quặc. Augustin-Louis Cauchy đưa ra một ví dụ từ khá sớm, chính là thung lũng trong câu chuyện này. Ông nhận thấy mọi đạo hàm của nó tại $0$ đều bằng $0$, nên chuỗi Taylor của nó hội tụ ở khắp nơi mà chỉ bằng hàm số tại $0$. Vào những năm 1870, Paul du Bois-Reymond dựng một ví dụ khác: một hàm số liên tục có chuỗi Fourier, tức một tổng vô hạn những con sóng, phân kỳ tại một điểm.

*Nguồn: "The function concept" và "Paul du Bois-Reymond", MacTutor, Đại học St Andrews.*
