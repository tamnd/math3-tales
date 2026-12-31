---
title: Lùi một bước khỏi mép sáng
form: 2
quote: "Tôi đếm hơn một nghìn sợi bấc cho một ông khách. Hóa ra ông ấy chỉ đang tìm kính."
by: "Bác giữ đèn, nói vọng từ trên thang xuống"
---

Trong can còn đủ dầu cho một trăm sợi bấc, mà đèn thì có vô số sợi. Bác giữ đèn đành phải chọn. Thắp ít quá, khách sẽ đọc sai độ cao. Thắp nhiều quá, can dầu cạn trước giờ đóng cửa.

Sai không quá một sợi tóc thì bác coi là nhỏ, mà ở xưởng thừng, một sợi tóc là $\frac1{1000}$ gang. Phải thắp bao nhiêu sợi để khách đứng chỗ nào trong vòng sáng cũng không đọc sai quá một sợi tóc?

## Còn thiếu bao nhiêu

Vẫn là ngọn đèn đầu tiên, sợi nào cũng mang nhãn $1$. Vòng sáng đi từ $-1$ đến $1$, và ở vạch $x$ chấm sáng đứng yên tại độ cao $\frac1{1-x}$ gang. Giả sử có $k$ sợi đang cháy, từ sợi số $0$ đến sợi số $k-1$. Khi đó còn thiếu các phần góp kể từ sợi số $k$:

$$x^k+x^{k+1}+x^{k+2}+\cdots=x^k\,(1+x+x^2+\cdots)=\frac{x^k}{1-x}.$$

Ở vạch $0{,}5$, số này nhỏ đi rất nhanh. Sau $10$ sợi còn thiếu $\frac1{512}$ gang, sau $11$ sợi còn thiếu $\frac1{1024}$ gang, chưa tới một sợi tóc. Alice tính tiếp cho ba vạch nữa.

| Vạch | Độ cao khi đứng yên | Số sợi bấc để sai không quá một sợi tóc |
|---:|---:|---:|
| 0,5 | 2 | 11 |
| 0,9 | 10 | 88 |
| 0,95 | 20 | 194 |
| 0,99 | 100 | 1146 |

(Trần xưởng cao $20$ gang. Ở những vạch quá $0{,}95$, chấm sáng sẽ nằm cao hơn trần, nên ta chỉ tính thôi.)

Các số tăng vọt, vì hai lẽ. Càng gần mép, các phần góp càng co lại chậm, mà độ cao phải lấp thì càng lớn. Thành ra mỗi vị khách cần một số sợi bấc riêng, và ai đứng gần mép hơn thì cần nhiều hơn.

![Hình 1. Đường cong của ngọn đèn đầu tiên cùng độ cao sau 5, 11 và 20 sợi bấc. Ở giữa thì không phân biệt nổi. Về phía mép bên phải, đường nào cũng tụt lại. Ở đầu bên trái, 5 và 11 sợi cho độ cao hơi thừa, 20 sợi thì hơi thiếu.](figs/01-vi.svg)

![Hình 2. Bốn vị khách cần bao nhiêu sợi bấc. Hai người cuối chỉ đứng cách nhau 0,04.](figs/02-vi.svg)

## Ván cược hai nước đi

"Vậy bác tìm một con số đủ lớn cho tất cả mọi người," bác giữ đèn nói. "Bác cá một cái bánh kếp là tìm được." Oliver nhận lời. Luật chơi rất ngắn. Trước hết bác giữ đèn nói số sợi bấc. Sau đó Oliver ra đứng ở một vạch bên trong vòng sáng. Nếu ở đó còn thiếu quá một sợi tóc, cái bánh thuộc về cậu.

Để đỡ tốn dầu, hai người chơi mà không thắp đèn. Bác giữ đèn trèo lên thang, lấy ngón tay đếm $88$ sợi bấc rồi trèo xuống. Oliver ra đứng ở vạch $0{,}95$, và Alice ngồi tính. Bác lại trèo lên đếm tiếp. Lúc bác xuống tới nơi, Oliver nhích sang phải một bước nhỏ.

| Ván | Số sợi bấc | Oliver đứng ở vạch | Độ cao khi đứng yên | Còn thiếu, gang |
|---:|---:|---:|---:|---:|
| 1 | 88 | 0,95 | 20 | 0,22 |
| 2 | 194 | 0,99 | 100 | 14,2 |
| 3 | 1146 | 0,999 | 1000 | 318 |

Ván sau thiếu nhiều hơn ván trước, và không có cách nào khá hơn. Bên trong vòng sáng, mỗi phần góp của ngọn đèn này nhiều nhất là $1$ gang. Vì thế dù ở vạch nào, $88$ sợi bấc cũng chỉ đưa chấm sáng lên tới $88$ gang là cùng. Nhưng ở vạch $\frac{88}{89}$, chấm sáng phải đứng ở $89$ gang, vì $1-\frac{88}{89}$ là $\frac1{89}$. Tại đó còn thiếu ít nhất trọn một gang. Cũng theo cách ấy, để thắng $k$ sợi bấc, Oliver ra vạch $\frac k{k+1}$, nơi chấm sáng phải đứng ở $k+1$ gang. Bác giữ đèn nói số nào thì cũng có một vạch như thế chờ sẵn. Vậy không có số sợi bấc nào đủ cho cả vòng sáng.

Sau đó hai người đổi phiên. Oliver phải chọn chỗ đứng trước, rồi bác giữ đèn mới nói số. Lần này bác thắng liên tục: ở từng vạch riêng lẻ, các phần góp có tổng hữu hạn, nên có một số sợi bấc đủ *cho vạch đó*. Đổi thứ tự là đổi hẳn lời hứa. "Vạch nào cũng đọc được" là kiểu chơi thứ hai, ở đó số sợi bấc được phép thay đổi theo vạch. "Một con số đủ cho mọi vạch cùng lúc" là kiểu chơi thứ nhất, và lời hứa này nặng hơn.

![Hình 3. Cùng một cuộc cá cược, hai thứ tự. Ai đi sau, người ấy thắng.](figs/03-vi.svg)

::: {.verse}
**Ai đi trước**

| Bác mà hô trước một câu,
| Cháu ra gần mép, bác đâu gỡ hòa.
| Cháu mà đứng trước, hóa ra
| Bác thêm đủ bấc, thế là bác ăn.
:::

## Dây thừng chăng ngang xưởng

Mất ba cái bánh kếp, bác giữ đèn đi lấy thứ duy nhất mà xưởng thừng không bao giờ thiếu. Bác chăng một sợi dây thừng ngang sàn ở vạch $0{,}9$ và một sợi nữa ở vạch $-0{,}9$. "Khách chỉ được đứng giữa hai sợi dây," bác nói. "Bây giờ bác hô $88$."

Oliver đi tới đi lui giữa hai sợi dây mà không tìm ra vạch nào giúp được mình. Ở vạch $x$ bên phải còn thiếu $\frac{x^{88}}{1-x}$. Khi $x$ tăng, tử số lớn lên còn mẫu số nhỏ đi, nên phân số lớn lên. Bởi vậy vạch xấu nhất là vạch ngay chỗ chăng dây, mà ở đó $88$ sợi bấc đã đủ. Bên trái, ở vạch $-x$, các phần góp còn thiếu có độ lớn y như thế, nhưng cộng và trừ xen kẽ nhau nên bù trừ bớt. Sai số ở đó còn nhỏ hơn. Vậy một con số dùng được cho mọi vạch từ $-0{,}9$ đến $0{,}9$.

![Hình 4. Một dải rộng một gang ở trên và một gang ở dưới đường cong. Với 22 sợi bấc, độ cao nằm gọn trong dải ở giữa hai sợi dây, rồi lọt ra ngoài dải khi vừa qua sợi dây bên phải.](figs/04-vi.svg)

Điều này có tên gọi. Cho trước một sai số, nhỏ bao nhiêu cũng được. Nếu bao giờ cũng tìm được một số sợi bấc để từ đó trở đi, cả đoạn không ai đọc sai quá mức ấy, ta nói chuỗi **hội tụ đều** trên đoạn đó. Giữa hai sợi dây thì chuỗi này hội tụ đều. Trên cả vòng sáng thì không.

## Một mức chặn không có x

Có phải chỉ ngọn đèn này mới dễ tính như vậy? Công thức $\frac1{1-x}$ đã giúp ta, mà phần lớn các ngọn đèn không có công thức nào ngắn như thế. Bác giữ đèn bèn treo lên một ngọn đèn với các nhãn khác, $c_0,c_1,c_2,\ldots$, có vòng sáng dừng ở $R$. Bác chăng dây ở $-r$ và $r$, với $r$ nhỏ hơn $R$.

Từ giờ, "phía trong dây" là phía có treo đèn. Mọi vạch ở đó đều cách đèn không xa hơn sợi dây. Ở câu chuyện đầu ta đã thấy điều đó nghĩa là gì: phần góp $c_nx^n$ có độ lớn không vượt quá phần góp ở chỗ chăng dây, tức $|c_n|r^n$. Hãy xét một vị khách ở vạch $x$ khi có $k$ sợi bấc đang cháy. Độ cao người ấy đọc thiếu nhiều nhất là

$$|c_k|r^k+|c_{k+1}|r^{k+1}+|c_{k+2}|r^{k+2}+\cdots$$

Thử tìm $x$ trong dòng này xem. Không thấy đâu cả. Cả dòng chỉ là một con số, chung cho mọi vị khách và tính cho trường hợp xấu nhất. Ta gọi con số ấy là *hóa đơn*. Khi $k$ lớn dần, hóa đơn nhỏ tùy ý. Đó là vì sợi dây nằm bên trong vòng sáng, mà ở đó chuỗi vẫn hội tụ khi mọi dấu đều đổi thành cộng. Một tổng đã hữu hạn thì phần còn lại sau $k$ số hạng tiến về $0$. Cho nên phía trong dây, chuỗi lũy thừa nào cũng hội tụ đều.

![Hình 5. Các phần góp của ngọn đèn đầu tiên kể từ sợi số 4, ở chỗ chăng dây và ở hai vạch phía trong. Cột ở mỗi vạch không cao hơn cột ở chỗ chăng dây.](figs/05-vi.svg)

Tờ hóa đơn này có ích lắm. Chưa thắp sợi nào, ta đã biết cần bao nhiêu sợi, kể cả khi chỉ cho phép sai một phần triệu gang.

| Nhãn | Chăng dây ở vạch | Số sợi bấc để sai không quá một phần triệu |
|---|---:|---:|
| $1,1,1,\ldots$ | 0,5 | 21 |
| $1,1,1,\ldots$ | 0,9 | 153 |
| $1,1,\frac1{2!},\frac1{3!},\ldots$ | 1 | 10 |

Ở ngọn đèn cuối bảng, $3!$ là $1\cdot2\cdot3$, và cứ thế tiếp tục. Hóa đơn sau $10$ sợi là $\frac1{10!}+\frac1{11!}+\cdots$. Mỗi số hạng nhiều nhất bằng $\frac1{11}$ số hạng ngay trước, nên tất cả cộng lại nhiều nhất là $\frac1{10!}\cdot\frac{11}{10}$, khoảng $0{,}0000003$. Mười sợi là đủ cho mọi vị khách từ $-1$ đến $1$.

Có khi nào được chăng dây ở ngay mép sáng không? Được, nếu hóa đơn tại đó hữu hạn. Ngọn đèn có các phần góp $\frac{x^n}{n^2}$, kể từ sợi số $1$, có $R=1$. Chăng dây ở $r=1$ thì các độ lớn là $1,\frac14,\frac19,\ldots$, và ta đã biết tổng này hữu hạn. Vậy với ngọn đèn này, một con số đủ cho mọi vạch từ $-1$ đến $1$, kể cả hai vạch ở mép.

## Vì sao đường cong không có chỗ nhảy

Alice đang nhìn bức tường. Khi mới có một số sợi bấc cháy, độ cao là một đa thức, và đường cong của đa thức thì không có chỗ nhảy. Nhưng đường cong đầy đủ do vô số sợi bấc làm nên. Ở một chương trước, các đường cong trơn tru $x,x^2,x^3,\ldots$ lại có giới hạn bị nhảy bậc: trước vạch $1$ là $0$, tại vạch $1$ là $1$. Đường cong của ta có thể như thế không?

Giả sử tại một vạch phía trong dây, đường cong nhảy $1$ gang. Ta thắp nhiều sợi bấc, đến khi ở mọi vạch phía trong dây chỉ còn thiếu nhiều nhất $0{,}1$ gang. Đường cong của số sợi ấy không có chỗ nhảy, nên ở thật gần vạch đang xét, nó thay đổi chưa tới $0{,}1$. Bây giờ hãy đi từ vạch ấy sang một vạch gần bên. Lúc đầu, đường cong đầy đủ cách đa thức nhiều nhất $0{,}1$. Đa thức thay đổi chưa tới $0{,}1$. Sang vạch mới, đường cong đầy đủ lại cách đa thức nhiều nhất $0{,}1$. Cộng cả ba lại chưa tới $0{,}3$ gang, không đủ chỗ cho một bước nhảy $1$ gang. Thay $1$ gang bằng độ cao nào nhỏ hơn cũng được, chỉ cần lấy dải hẹp hơn. Vậy hai vạch gần nhau thì có độ cao gần nhau, muốn gần bao nhiêu cũng được: phía trong dây, đường cong đầy đủ là liên tục.

![Hình 6. Bên trái, bước nhảy 1 gang không lọt được vào dải 0,1 quanh một đường cong không có chỗ nhảy. Bên phải, với mỗi vạch bên trong vòng sáng, có thể chăng dây ở giữa vạch ấy và mép.](figs/06-vi.svg)

Thế còn những vạch giữa sợi dây và mép sáng? Lấy vạch $0{,}98$. Ta chăng dây ở $0{,}99$, tức là chính giữa vạch ấy và mép, và bây giờ vạch $0{,}98$ đã nằm phía trong một sợi dây. Vạch nào bên trong vòng sáng cũng làm thế được, vì giữa vạch ấy và mép lúc nào cũng có một điểm giữa. Do đó đường cong liên tục trên cả vòng sáng, tuy không có số sợi bấc nào đủ cho cả vòng. Muốn xét chỗ nhảy, ta chỉ nhìn một vạch và các vạch kề bên, mà với chừng ấy vạch thì một sợi dây là đủ. Về hai vạch ở mép, lý lẽ này không cho biết điều gì.

## Con đường đã đi

![Hình 7. Một số sợi bấc cho mọi vạch: khi nào có, và có rồi thì được gì.](figs/07-vi.svg)

::: {.verse}
**Dây thừng**

| Mép kia chớ buộc dây vào,
| Lùi ra một bước, chỗ nào cũng yên.
| Đủ cho người đứng sát bên
| Sợi dây, thì đủ cho miền phía trong.
| Vạch ngoài dây ấy thì không,
| Giữa đường tới mép, ta vòng dây thêm.
:::

Tối hôm ấy, hai sợi dây vẫn chăng ở $-0{,}9$ và $0{,}9$, và $88$ sợi bấc cháy. Khách khứa ai cũng hài lòng. Alice cầm một thanh gỗ dài và thẳng áp lên tường, sao cho thanh gỗ chỉ chạm vào đường cong ánh sáng ở vạch $0{,}5$. Đường cong này dốc bao nhiêu? Mỗi sợi bấc riêng lẻ vẽ ra một đường cong $c_nx^n$, và độ dốc của đường ấy thì ta biết. Liệu có thể hỏi từng sợi bấc một rồi cộng các câu trả lời lại không?

## Bí mật toán học

> Cho $\sum c_nx^n$ có bán kính hội tụ $R$, và $0<r<R$. Với mọi $x$ thỏa mãn $|x|\le r$ và mọi $k$:
>
> $$\left|f(x)-s_k(x)\right|\le\sum_{n\ge k}|c_n|\,r^n$$
>
> Vế phải không chứa $x$ và tiến về $0$ khi $k$ lớn dần. Vì thế chuỗi hội tụ đều trên đoạn $[-r,r]$, và tổng $f$ liên tục trên cả khoảng $(-R,R)$.

$f(x)$ là tổng đầy đủ, còn $s_k(x)=c_0+c_1x+\cdots+c_{k-1}x^{k-1}$ là phần do $k$ sợi đầu tiên góp lại. Dấu $\sum_{n\ge k}$ cộng kể từ sợi số $k$. "Hội tụ đều" nghĩa là: với mỗi sai số $\varepsilon>0$ có một số $N$ sao cho với mọi $k\ge N$ và mọi $x$ trong đoạn, sai số không quá $\varepsilon$. Đoạn $[-r,r]$ gồm cả hai đầu, khoảng $(-R,R)$ thì không. Nếu $R=\infty$, $r$ có thể là số dương bất kỳ. Trên chính khoảng $(-R,R)$, chuỗi không nhất thiết hội tụ đều. Nếu $\sum|c_n|R^n$ hữu hạn thì được lấy $r=R$. Đây là tiêu chuẩn Weierstrass cho chuỗi hàm, với các mức chặn $|c_n|r^n$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phần còn thiếu | Phần góp của những sợi bấc chưa thắp | Biết một độ cao đọc được chính xác đến đâu |
| Hội tụ đều | Bác giữ đèn hô số trước, Oliver chọn vạch sau | Một đa thức dùng cho cả một đoạn |
| Không đều trên cả vòng sáng | Gặp $k$ sợi bấc, Oliver ra đứng ở $\frac k{k+1}$ | Cẩn thận khi tới gần mép |
| Phía trong dây thừng | Vạch xấu nhất là chỗ chăng dây | Một tờ hóa đơn cho mọi vạch |
| Không có chỗ nhảy | Dải hẹp quanh một đường cong không có chỗ nhảy | Tổng của chuỗi là hàm liên tục |
| Chăng dây ở chính giữa | Giữa một vạch và mép luôn còn chỗ | Tới được từng vạch của vòng sáng |

## Thử nghĩ xem

1. Với ngọn đèn đầu tiên, cần bao nhiêu sợi bấc cho các vạch từ $-0{,}5$ đến $0{,}5$ nếu được phép thiếu $\frac1{50}$ gang?
2. Ta muốn biết đường cong của ngọn đèn đầu tiên có nhảy ở vạch $0{,}7$ hay không. Có thể chăng dây ở đâu? Chăng ngay ở $0{,}7$ có được không?
3. Oliver nói: "Vạch nào trong vòng sáng cũng đọc được. Vậy bác cứ lấy số sợi bấc lớn nhất trong các số mà các vạch cần." Sai ở đâu?

::: {.answers}
**Lời giải.** 1. Vạch xấu nhất là $0{,}5$, ở đó sau $k$ sợi còn thiếu $\frac{0{,}5^k}{0{,}5}$. Sau $6$ sợi còn thiếu $\frac1{32}$, sau $7$ sợi còn thiếu $\frac1{64}$. Vậy $7$ sợi là đủ. 2. Chăng ở đâu giữa $0{,}7$ và $1$ cũng được, chẳng hạn ở $0{,}85$. Nếu chăng ngay ở $0{,}7$ thì các vạch kề bên phải nằm phía ngoài dây, mà muốn xét chỗ nhảy phải nhìn cả hai bên. 3. Không có số nào lớn nhất. Các vạch $\frac12,\frac23,\frac34,\ldots$ cần ngày càng nhiều sợi bấc, không có giới hạn.
:::

## Ghi chú lịch sử

**Người nghiên cứu thấu kính.** Năm 1846, Philipp Ludwig von Seidel viết luận án về hình dạng tốt nhất của gương trong kính thiên văn. Sáu tháng sau ông nộp bản luận án thứ hai, lần này về giải tích. Về sau ông nghiên cứu thấu kính, và năm loại sai lệch của một thấu kính được mô tả bằng các tổng Seidel. Ông cũng đưa ra khái niệm hội tụ không đều. Không chỉ mình ông tới gần khái niệm ấy: một bài báo về chuyện này nêu tên Cauchy, Stokes và Seidel ngay trong nhan đề, rồi hỏi liệu có người thứ tư hay không. Ông dùng xác suất trong thiên văn, rồi áp dụng nó để xét một số bệnh xuất hiện thường xuyên đến mức nào. Bệnh ở mắt buộc ông phải nghỉ hưu sớm.

*Nguồn: "Philipp Ludwig von Seidel", và danh sách bài báo trong mục "George Gabriel Stokes", MacTutor, Đại học St Andrews.*
