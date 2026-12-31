---
title: Đường cong và ngọn đèn của nó
form: 2
quote: "Xin làm giúp một ngọn đèn theo đường cong gửi kèm. Vết cà phê không phải là đường cong."
by: "Một đơn đặt hàng tới cùng chuyến thư sáng"
---

Đến trưa, trên bàn thợ của xưởng thừng đã có ba đơn đặt hàng. Tờ thứ nhất vẽ một con sóng. Tờ thứ hai vẽ một cái cầu trượt mãi không chạm hẳn xuống đất. Tờ thứ ba của giáo sư Abel, trông như giấy trắng, phải đưa ra cửa sổ soi mới thấy nét vẽ.

Khách nào cũng muốn như nhau. Đèn phải chiếu lên tường đúng đường cong của họ, ở từng vạch trong vòng sáng, chứ không được na ná.

## Đo ở một vạch

Cách làm đã có từ câu chuyện trước. Nếu quả thật có ngọn đèn vẽ ra một đường cong, các nhãn của đèn đo được ngay ở vạch bên dưới: độ cao là $c_0$, độ dốc là $c_1$, còn đạo hàm cấp $n$ là $n!\,c_n$. Vậy cứ lấy đường cong $f$, đo mọi đạo hàm của nó ở vạch $0$, chia mỗi số cho $n!$ tương ứng rồi treo kết quả lên các sợi bấc. Ngọn đèn làm ra như thế,

$$f(0)+f'(0)\,x+\frac{f''(0)}2\,x^2+\frac{f'''(0)}6\,x^3+\cdots,$$

được gọi là **chuỗi Taylor** của $f$ tại $0$. Nếu dừng sau sợi số $n$, ta có đa thức Taylor của một chương trước.

Nhưng hãy đọc lại cách làm ấy. Nó mở đầu bằng chữ "nếu". Nó cho biết ngọn đèn phải mang những nhãn nào, trong trường hợp có ngọn đèn ấy. Còn đèn làm xong có vẽ ra đường cong hay không thì nó không nói. Ở đây có tới hai câu hỏi: đèn có đọc được không, và độ cao đọc được có đúng không?

## Đơn thứ nhất: con sóng

Con sóng là $\sin x$. Các đạo hàm của nó dễ tìm, vì chúng đi vòng tròn: $\sin x$, rồi $\cos x$, rồi $-\sin x$, rồi $-\cos x$, rồi lại từ đầu. Đo ở vạch $0$ thì được

| Đạo hàm cấp | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Đo ở vạch 0 | 0 | 1 | 0 | −1 | 0 | 1 |
| Nhãn | $0$ | $1$ | $0$ | $-\frac16$ | $0$ | $\frac1{120}$ |

Bác giữ đèn treo các nhãn lên, và đèn cho $x-\frac{x^3}6+\frac{x^5}{120}-\cdots$. Ở vạch nào cũng đọc được đèn này, vì tỉ số giữa hai sợi đang cháy liền nhau tiến về $0$.

![Hình 1. Con sóng và ngọn đèn sau các sợi số 1, 3, 5, 7 và 9. Thêm một sợi bấc là bám theo con sóng được xa hơn một chút.](figs/01-vi.svg)

Nhưng đó có phải con sóng không? Alice xét hiệu $d$ giữa con sóng và ngọn đèn sau sợi số $n$. Ở vạch $0$, hai bên khớp nhau về độ cao và về mọi đạo hàm đến cấp $n$. Vậy tại đó $d$ có độ cao $0$, độ dốc $0$, và cứ thế cho đến đạo hàm cấp $n$. Còn đạo hàm cấp $n+1$ của $d$ là của riêng con sóng, vì đa thức không còn đạo hàm cấp ấy. Số này ở đâu cũng nằm giữa $-1$ và $1$.

Bây giờ hãy đi từ vạch $0$ sang vạch $x$ ở bên phải, và gỡ dần từng cấp đạo hàm. Đạo hàm cấp $n$ của $d$ xuất phát từ $0$ và thay đổi với tốc độ nhiều nhất là $1$, nên ở vạch $x$ nó nhiều nhất là $x$. Đạo hàm cấp ngay dưới cũng xuất phát từ $0$, tốc độ nhiều nhất là $x$, nên nó nhiều nhất bằng diện tích $\frac{x^2}2$. Cấp tiếp theo nhiều nhất là $\frac{x^3}6$. Sau $n+1$ bước như thế ta gặp chính $d$, và $d$ nhiều nhất là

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

Các mức chặn tiến về $0$. Từ $\frac{3^n}{n!}$ sang số kế tiếp phải nhân với $\frac3{n+1}$, và kể từ $n=5$ thừa số ấy không quá $\frac12$. Ở vạch $100$ phải đợi lâu hơn, đến khi $n+1$ lớn hơn $200$, nhưng rồi mọi chuyện cũng diễn ra như vậy. Vậy đèn vẽ đúng con sóng, ở mọi vạch trên đường thẳng. Đơn thứ nhất đã xong.

Lý lẽ ấy dùng được cho mọi đường cong có các đạo hàm không lớn lên quá dữ dội. Nếu từ vạch $0$ đến vạch $x$, đạo hàm cấp $n$ nhiều nhất là $M\cdot K^n$, với hai số $M$ và $K$ cố định cho mọi $n$, thì mức chặn là $M\frac{(K|x|)^{n+1}}{(n+1)!}$, và mức này cũng tiến về $0$.

## Đơn thứ hai: cái cầu trượt

Cầu trượt là đường cong $\frac1x$. Ở vạch $0$ chẳng có gì để đo, vì đường cong đứt ở đó. Bác giữ đèn bèn treo ngọn đèn này trên vạch $1$. Khi ấy các sợi bấc tính theo khoảng cách $x-1$, và ta đo ở vạch $1$. Các đạo hàm tại đó là $1,-1,2,-6,24,\ldots$, cấp $n$ là $(-1)^n\,n!$. Chia cho $n!$ thì được các nhãn $1,-1,1,-1,\ldots$, và đèn cho

$$1-(x-1)+(x-1)^2-(x-1)^3+\cdots$$

Các đạo hàm này lớn lên như $n!$, nhanh hơn mọi $M\cdot K^n$, nên lý lẽ dùng cho con sóng không giúp được gì. Nhưng tổng này thì ta biết. Đây là chuỗi hình học, phần góp sau bằng phần góp trước nhân với $-(x-1)$. Nếu $|x-1|<1$, tổng là $\frac1{1+(x-1)}=\frac1x$. Vậy đèn vẽ đúng cầu trượt, ở giữa vạch $0$ và vạch $2$. Qua khỏi vạch $2$, cầu trượt còn kéo dài, còn đèn thì tối.

![Hình 2. Cầu trượt 1/x và ngọn đèn treo trên vạch 1. Giữa 0 và 2, đèn vẽ đúng đường cong. Sau vạch 2 chỉ còn đường cong.](figs/02-vi.svg)

Người khách vừa ý, vì phòng nhà ông cũng ngắn. Còn Alice ghi lại hai điều. Chặn các đạo hàm là một cách để chứng tỏ đèn vẽ đúng, và còn những cách khác. Nếu tìm được một chuỗi lũy thừa cho đường cong, bằng bất cứ lối nào, thì đó chính là chuỗi Taylor, vì chỉ có một chuỗi thôi.

## Đơn thứ ba: thung lũng

Giáo sư Abel đích thân tới xưởng. "Đường cong của tôi là một thung lũng," ông nói. "Mời các bạn đo ở vạch $0$." Trên tờ giấy của ông là đường cong

$$g(x)=e^{-1/x^2}\quad\text{khi }x\neq0,\qquad g(0)=0.$$

Ở những vạch rất xa, thung lũng lên cao gần $1$ gang. Càng vào giữa càng phẳng. Phẳng đến mức nào thì Alice phải tự tính mới tin.

| Vạch | 2 | 1 | 0,5 | 0,3 | 0,2 | 0,1 |
|---|---:|---:|---:|---:|---:|---:|
| Độ cao | 0,78 | 0,37 | 0,018 | 0,000015 | $1{,}4\cdot10^{-11}$ | $3{,}7\cdot10^{-44}$ |

Ở vạch $0{,}1$, sau dấu phẩy có tới $43$ chữ số $0$ rồi mới đến một chữ số khác. Phần góp $x^{10}$ của một sợi bấc ở đó là $10^{-10}$, so ra vẫn là cả một quả núi. Với sợi bấc nào cũng thế, miễn là đến đủ gần vạch $0$: thung lũng phẳng hơn mọi lũy thừa $x^n$.

![Hình 3. Nửa đơn vị đầu tiên của sàn, phóng to theo chiều cao. Gần vạch 0, thung lũng nằm dưới cả ba lũy thừa.](figs/03-vi.svg)

Vậy ở vạch $0$ ta đo được gì? Độ cao là $0$. Độ dốc là $0$. Độ dốc của độ dốc là $0$. Một chương trước đã tính mọi đạo hàm của đường cong này tại $0$, và cấp nào cũng bằng $0$. (Ở đây ta tạm tin kết quả ấy. Nhìn các độ cao trong bảng thì cũng dễ tin.) Do đó các nhãn là

$$0,\;0,\;0,\;0,\;\ldots$$

Bác giữ đèn treo số không lên vô số sợi bấc. Trong đời bác chưa làm ngọn đèn nào ít tốn dầu đến thế. Rồi bác thắp đèn, và ở vạch nào trên sàn, chấm sáng cũng nằm yên ở độ cao $0$. Đèn này đọc được khắp nơi, vòng sáng không có mép, chẳng vạch nào tối. Có điều, thứ đọc được chỉ là một mặt sàn. Thung lũng dốc lên ở hai bên, còn đèn chỉ khớp với nó ở vạch $0$, không khớp ở vạch nào khác.

![Hình 4. Thung lũng và ngọn đèn của nó. Đèn cho một đường nằm ngang ở độ cao 0. Chỉ ở vạch 0 hai bên mới cao bằng nhau.](figs/04-vi.svg)

::: {.verse}
**Ngọn đèn toàn số không**

| Cao không, dốc cũng là không,
| Đạo hàm cấp mấy đo xong cũng bằng.
| Thắp lên, một nét thẳng băng
| Nằm im dưới đất, giống chăng thung này?
| Giống nhau một chỗ này đây:
| Vạch không. Còn lại, đất đầy dốc lên.
:::

## Hai đường cong, một dãy nhãn

Có ai tính sai không? Không ai cả. Giáo sư đặt tờ giấy của mình lên tờ thứ nhất rồi vẽ đường cong thứ ba: con sóng cộng với thung lũng, $\sin x+g(x)$. Ở vạch $2$, đường này cao hơn con sóng quá ba phần tư gang. Nhưng ở vạch $0$, thung lũng không thêm gì, cả vào độ cao lẫn vào bất cứ đạo hàm nào. Cho nên hai đường cong cho cùng số đo ở vạch $0$, cùng các nhãn, và cùng một ngọn đèn.

![Hình 5. Con sóng, và con sóng cộng thung lũng. Ở vạch 0 mọi đạo hàm của chúng khớp nhau, nên cả hai dẫn tới cùng một ngọn đèn. Đèn ấy vẽ đường thấp hơn.](figs/05-vi.svg)

Một ngọn đèn chỉ vẽ một đường cong. Đèn không thể chiều cả hai, và ở đây con sóng mới đúng. Biết mọi đạo hàm tại một vạch, dù là vô số số đo, vẫn chưa biết đường cong ở ngay bên cạnh. Câu chuyện trước nói: hai *ngọn đèn* vẽ cùng một đường cong thì có cùng các nhãn. Nó chưa bao giờ nói hai *đường cong* có cùng các nhãn thì bằng nhau.

Lý lẽ dùng cho con sóng gãy ở chỗ nào? Với thung lũng, hiệu giữa đường cong và ngọn đèn là cả thung lũng, thắp thêm sợi nào cũng vẫn thế. Hiệu ấy không nhỏ đi. Vì vậy các đạo hàm ở gần vạch $0$ không thể nằm dưới một mức $M\cdot K^n$ nào, tuy ngay tại vạch $0$ chúng đều là $0$. Phải biết các đạo hàm ở quanh vạch, chỉ biết ở chính vạch thì chưa đủ.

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
> Giả sử có hai số $M$ và $K$ sao cho $|f^{(n)}(x)|\le M K^n$ với mọi $n$ và mọi $x$ thỏa mãn $|x-a|<r$. Khi đó chuỗi hội tụ về $f(x)$ với mọi $x$ như thế. Không có điều kiện nào như vậy, chuỗi có thể hội tụ về một thứ khác.

$f^{(n)}(a)$ là đạo hàm cấp $n$ tại vạch $a$, với $f^{(0)}=f$. Tổng đến $n$ là đa thức Taylor, hiệu giữa $f$ và đa thức ấy là phần dư Taylor, nhiều nhất bằng $\frac{M(K|x-a|)^{n+1}}{(n+1)!}$. Điều kiện này đủ chứ không cần: $\frac1x$ ở gần $1$ không thỏa mãn. $f$ là giải tích tại $a$ nếu chuỗi Taylor của nó tại đó hội tụ về $f$ trên một khoảng nào đó quanh $a$. Với $\sin$, $\cos$ và $e^x$, chuỗi hội tụ về chính hàm số ở khắp nơi. Mọi đạo hàm của $e^x$ là $e^x$, nên trên $-r<x<r$ ta lấy $M=e^r$ và $K=1$. Hàm $e^{-1/x^2}$, lấy giá trị $0$ tại $0$, có đạo hàm mọi cấp, nhưng không giải tích tại $0$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chuỗi Taylor | Đo ở một vạch, chia cho $n!$, treo nhãn lên | Ứng viên duy nhất cho ngọn đèn |
| Hai câu hỏi | Đọc được không? Có đúng không? | Khỏi lẫn cái này với cái kia |
| Mức chặn cho phần dư | Xuất phát từ các số $0$ rồi gỡ dần từng cấp đạo hàm | Chứng minh đèn vẽ đúng |
| Một vạch khác | Cầu trượt được đo ở vạch $1$ | Đến chỗ đường cong lành lặn |
| Thung lũng phẳng | Ngọn đèn toàn số không cho ra mặt sàn | Nhớ rằng một vạch không biết cả đường cong |
| Hàm giải tích | Gần vạch ấy, đường cong và đèn khớp nhau | Biết khi nào được tính bằng ngọn đèn |

## Thử nghĩ xem

1. Hãy tìm chuỗi Taylor của $\frac1{2-x}$ tại $0$ mà không đo một đạo hàm nào. Chuỗi vẽ đúng đường cong giữa hai vạch nào?
2. Hãy làm một ngọn đèn trên vạch $1$ cho đường cong $x^3$. Có bao nhiêu sợi bấc cháy?
3. Ngọn đồi thoai thoải $\frac1{1+x^2}$ có ngọn đèn $1-x^2+x^4-\cdots$. Đạo hàm cấp $10$ của ngọn đồi ở vạch $0$ là bao nhiêu?

::: {.answers}
**Lời giải.** 1. $\frac1{2-x}=\frac12\cdot\frac1{1-x/2}=\frac12+\frac x4+\frac{x^2}8+\cdots$, giữa $-2$ và $2$. Đó là chuỗi Taylor, vì đường cong này chỉ có một chuỗi lũy thừa. 2. Ở vạch $1$, độ cao là $1$, các đạo hàm là $3,6,6$, sau đó là $0$. Vậy $x^3=1+3(x-1)+3(x-1)^2+(x-1)^3$, có bốn sợi bấc cháy. 3. Nhãn của sợi số $10$ là $-1$, nên đạo hàm là $-10!=-3\,628\,800$.
:::

## Ghi chú lịch sử

**Viết sau lưng một lá thư.** Ngày 15 tháng 2 năm 1671, James Gregory viết cho John Collins về loại chuỗi này. Những ghi chép của ông khi tìm ra nó vẫn còn. Chúng nằm ở mặt sau một lá thư mà một người bán sách ở Edinburgh gửi cho ông ngày 30 tháng 1. Khi Collins trả lời rằng Newton cũng tìm được điều tương tự, Gregory quyết định chờ Newton công bố trước. Brook Taylor công bố chuỗi này năm 1715. Ông viết rằng ý tưởng đến từ một câu nhận xét của John Machin ở quán cà phê Child. Mãi đến năm 1785 người ta mới gọi nó là chuỗi Taylor.

*Nguồn: "James Gregory" và "Brook Taylor", MacTutor, Đại học St Andrews.*

**Đường cong phẳng của Cauchy.** Vào thời các nhà toán học còn tranh cãi hàm số là gì, người ta dựng ra nhiều ví dụ kỳ quặc. Augustin-Louis Cauchy đưa ra một ví dụ từ khá sớm, chính là thung lũng trong câu chuyện này. Ông nhận thấy mọi đạo hàm của nó tại $0$ đều bằng $0$, nên chuỗi Taylor của nó hội tụ ở khắp nơi mà chỉ bằng hàm số tại $0$. Năm 1876, Paul du Bois-Reymond dựng một ví dụ khác: một hàm số liên tục có chuỗi Fourier, tức một tổng vô hạn những con sóng, phân kỳ tại một điểm.

*Nguồn: "The function concept", MacTutor, Đại học St Andrews.*
