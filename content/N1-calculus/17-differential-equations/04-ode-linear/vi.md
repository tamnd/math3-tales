---
title: Mưa trên tuyết
form: 2
quote: "Ô này không phải để che tôi. Để che phép tính đấy."
by: "Oliver, ướt từ đầu đến chân"
---

Oliver đứng giữa cánh đồng tuyết trên cao, giương chiếc ô to nhất nhà, mà dưới ô chỉ có tuyết. Cậu đang che cho công thức. Từ truyện 17.2 cậu đã biết 1000 tấn tuyết sẽ ra sao khi mỗi ngày hao một phần mười, và phải vất vả lắm mới biết được. Bây giờ trời mưa, mà trong công thức của cậu thì không có mưa.

Giáo sư Abel lúc nào cũng cắm cọc khoanh đúng 1000 tấn, vì ông thích bắt đầu bằng một con số tròn. Cánh đồng này khuất nắng như chỗ trũng ở truyện 17.2. Nước mưa rơi xuống thì đông lại trong tuyết và nằm luôn ở đó như một phần của đống. Đầu ngày 0 chưa có giọt nào, nhưng rồi mỗi ngày mưa một to hơn: vào ngày $t$, mưa mang đến $t$ tấn mỗi ngày.

Được bốn phút thì gió lật ngược chiếc ô. Vậy là đành phải cho mưa vào phép tính.

## Cứ cộng thêm là xong?

Alice có một kế hoạch. Nếu không mưa thì chỗ tuyết cũ còn $1000e^{-t/10}$ tấn. Lượng mưa là một diện tích như ở Chương 11, và tính đến ngày $t$ là $\frac{t^2}{2}$ tấn. Vậy chỉ việc cộng hai số ấy.

| Ngày | Tuyết cũ còn lại | Mưa đã rơi | Alice cộng | Cánh đồng (tấn) |
|---:|---:|---:|---:|---:|
| 0 | 1000 | 0 | 1000 | 1000 |
| 10 | 368 | 50 | 418 | 405 |
| 20 | 135 | 200 | 335 | 249 |
| 30 | 50 | 450 | 500 | 255 |

Lúc đầu cũng gần khớp. Nhưng đến ngày 30, tổng của cô đã gần gấp đôi cánh đồng. Chỗ mưa còn lại đi đâu mất? Tan rồi. Một tấn mưa rơi vào ngày 5 thì từ ngày 5 đã là tuyết như mọi chỗ tuyết khác, và cũng hao mỗi ngày một phần mười của chính mình.

![Hình 1. Cánh đồng dưới cơn mưa mỗi ngày một to, và nét đứt là tổng của Alice. Cô quên rằng mưa đã nằm xuống thì cũng tan.](figs/01-vi.svg)

Tan nhiều hay ít còn tùy tất cả chỗ tuyết đang có, cũ lẫn mới, còn mưa nhiều hay ít chỉ tùy vào ngày. Vậy chỉ dẫn có hai phần:

$$y'=-\frac{y}{10}+t.$$

Có xếp lên hai tờ giấy ở truyện 17.3 được không? Chia cho $y$ thì phần mưa ở vế kia thành $\frac ty$, và tuyết lại lẫn vào đó. Một tổng không xếp riêng được như một tích. Nhưng chỉ dẫn này có một điểm hay khác. Ở đây $y$ và $y'$ chỉ đứng một mình, hoặc nhân với một hệ số chỉ tùy vào ngày, như $\frac1{10}y$ hay $t\,y$. Chỉ dẫn như thế gọi là **tuyến tính**. Chỉ dẫn $y'=y^2$ của quả cầu tuyết ở truyện 17.3 không tuyến tính, vì có bình phương.

## Lại nhờ đến cốc nước

Ở truyện 17.2 ta đã nhờ một cốc nước, lượng nước $w=e^{t/10}$ tăng theo đúng kiểu tuyết tan. Tuyết nhân cốc nước thì không đổi. Còn khi có mưa? Ta chuyển phần tan sang vế kia, $y'+\frac{y}{10}=t$, rồi lại dùng quy tắc đạo hàm của tích:

$$(yw)'=y'w+\frac{yw}{10}=w\left(y'+\frac{y}{10}\right)=w\,t.$$

Phần tan đã biến mất. Chỉ còn mưa nhân cốc nước, và trong đó không có $y$ nữa. Lần này tích có thay đổi, nhưng ta biết độ dốc của tích ở từng ngày, và Chương 11 cho phép từ độ dốc tìm lại chính tích ấy. Thừa số $w$ gọi là **thừa số tích phân**, vì nhân với nó xong thì lấy tích phân được.

Nhân như thế không phải vô cớ. Đến ngày 10, một tấn tuyết ban đầu chỉ còn $\frac1{2{,}72}$ tấn. Còn một tấn mưa rơi vào ngày 10 thì vẫn nguyên, nên đáng giá bằng 2,72 tấn tuyết ban đầu. Cốc nước tính đúng như vậy: ngày 0 cốc ở mức 1, ngày 10 ở mức 2,72. Nhờ thế, tuyết rơi vào những ngày khác nhau đều được đổi ra tuyết ban đầu, và khi ấy thì cộng được.

![Hình 2. Một tấn mưa được tính là bao nhiêu trên thang đo của cốc nước, tùy theo ngày rơi.](figs/02-vi.svg)

Giờ ta cộng dồn độ dốc $t\,e^{t/10}$. Dùng tích phân từng phần (Chương 11), ta được $10t\,e^{t/10}-\int10\,e^{t/10}\,dt$, tức là $(10t-100)e^{t/10}$. Thử lại rất nhanh: độ dốc của hàm này là $10e^{t/10}+(t-10)e^{t/10}=t\,e^{t/10}$. Vậy tích bằng hàm này cộng một số cố định. Lúc đầu tích là $1000\cdot1$, còn hàm là $-100$, nên số ấy là 1100. Chia cho lượng nước trong cốc:

$$y=10t-100+1100\,e^{-t/10}.$$

Đến ngày 30, số này là $200+54{,}8$, khoảng 255 tấn, đúng như ngoài đồng. Và cũng như ở truyện 17.2, ta không hề hỏi $y$ là nghiệm nào. Vậy với chỗ xuất phát này không còn nghiệm nào khác.

Lúc nào tuyết ít nhất? Lúc tan nhanh đúng bằng mưa, tức là khi $y=10t$. Thay $y$ vừa tìm được vào, $10t$ ở hai vế mất đi: $1100\,e^{-t/10}=100$, nên $t=10\ln11\approx24$. Đó là ngày 24, với 240 tấn. Sau đó cánh đồng lại dày lên, ngay giữa mùa tuyết tan.

## Cánh đồng trọc bên cạnh

Cạnh những chiếc cọc là một cánh đồng cũng rộng như thế nhưng đã bị gió quét sạch tuyết. Mưa rơi xuống đó y như bên này. Cánh đồng ấy xuất phát từ 0 tấn. Vậy lúc đầu tích là $0\cdot1$, hàm số vẫn là $-100$, và thay cho 1100 ta được số 100.

| Ngày | Xuất phát từ 1000 | Xuất phát từ 0 | Hiệu |
|---:|---:|---:|---:|
| 0 | 1000 | 0 | 1000 |
| 10 | 405 | 37 | 368 |
| 20 | 249 | 114 | 135 |
| 30 | 255 | 205 | 50 |
| 40 | 320 | 302 | 18 |

![Hình 3. Hai cánh đồng dưới cùng một cơn mưa. Hiệu của chúng tan như tuyết không mưa, và cả hai cùng tiến về một đường thẳng.](figs/03-vi.svg)

Cột cuối là người quen cũ. Đó là $1000e^{-t/10}$, chỗ tuyết khi không có mưa. Chẳng phải tình cờ. Hai cánh đồng nhận cùng một lượng mưa, nên mưa biến mất khỏi hiệu, và hiệu chỉ còn tan đi. Từ đó có một cách làm cho mọi chỗ xuất phát cùng một lúc: lấy một nghiệm có mưa, nghiệm nào cũng được, rồi cộng thêm mọi nghiệm không mưa.

$$\text{mọi nghiệm}=\underbrace{10t-100}_{\text{một nghiệm có mưa}}+\underbrace{C\,e^{-t/10}}_{\text{mọi nghiệm không mưa}}.$$

Chính đường thẳng $10t-100$ cũng là một nghiệm. Coi là một đống tuyết thì trước ngày 10 đường này vô nghĩa, vì nằm dưới 0, nhưng là thành viên trong họ thì vẫn làm được việc. Mọi ảnh hưởng của lượng tuyết ban đầu nằm cả ở phần $Ce^{-t/10}$, và phần ấy tắt dần. Bác Lummane đứng dưới chiếc ô hỏng từ nãy, nhìn hết cánh đồng này sang cánh đồng kia. Bác bảo đến ngày 40 thì vẫn còn phải cân mới biết, 320 tấn so với 302. Nhưng nếu trời cứ mưa như thế đến ngày 80 thì chỉ còn chênh một phần ba tấn, và không ai đoán được cánh đồng nào từng trọc.

::: {.verse}
**Hai cánh đồng**

| Bên này tuyết trắng đầy đồng,
| Bên kia gió quét nên không còn gì.
| Mưa rơi chẳng hỏi điều chi,
| Chia đều hai phía, rầm rì mênh mang.
| Bên đầy vơi xuống nhẹ nhàng,
| Bên không mỗi sáng lại càng tuyết dày.
| Tám mươi ngày nữa về đây,
| Hỏi đồng nào trọc những ngày đầu tiên?
:::

## Những nút bấc thì nhớ dai

Có phải chỉ dẫn tuyến tính nào cũng quên chỗ xuất phát không? Ở truyện 17.1 thì ngược lại. Bồn nước theo $y'=y-x$, và hai nút bấc cách nhau 20 xentimét cuối cùng cách nhau 4 mét. Chỉ dẫn ấy cũng tuyến tính. Ta viết cả hai theo cùng một dạng, dòng trên dòng dưới:

| Chỉ dẫn | Hệ số của $y$ | Hiệu của hai nghiệm sẽ ra sao |
|---|---:|---|
| Tuyết: $y'+\frac1{10}y=t$ | $+\frac1{10}$ | giảm dần theo $e^{-t/10}$ |
| Bồn nước: $y'-y=-x$ | $-1$ | lớn dần theo $e^{x}$ |

Mưa hay đá ở vế phải không ảnh hưởng gì đến câu hỏi này, vì chúng biến mất khỏi hiệu. Nếu hệ số của $y$ là một số dương thì hai nghiệm cạnh nhau tiến lại gần nhau, và chỗ xuất phát bị quên. Nếu là một số âm thì chúng tách xa nhau, và một sai lệch nhỏ lúc đầu thành ra lớn.

![Hình 4. Bên trái, mọi nghiệm của cánh đồng tuyết chụm lại. Bên phải, các nghiệm của bồn nước tỏa ra.](figs/04-vi.svg)

Trong bệnh viện người ta cần trường hợp thứ nhất. Một chai truyền nhỏ giọt đưa vào người bệnh 20 miligam thuốc mỗi giờ, và giả sử cơ thể thải đi mỗi giờ một phần mười lượng thuốc đang có. Chỉ dẫn là $y'+\frac{y}{10}=20$. Có một nghiệm đứng yên, 200 miligam: ở mức ấy vào bao nhiêu thì ra bấy nhiêu. Mọi nghiệm khác đều tiến về đó, và độ chênh được nhân với $e^{-t/10}$. Nhưng ai xuất phát từ 0 thì phải sau khoảng 23 giờ mới đạt 90 phần trăm mức này. Nếu không đợi lâu thế được, người ta cho một liều lớn ngay từ đầu, 200 miligam một lần, rồi để chai truyền giữ nguyên mức ấy. Cơ thể thải đi một tỉ lệ cố định chỉ là một giả thiết. Với nhiều loại thuốc thì khá khớp, với một số loại khác thì không.

![Hình 5. Chai truyền nhỏ giọt. Không có liều đầu thì lâu mới lên đến mức, có liều đầu thì đạt mức ngay.](figs/05-vi.svg)

## Con đường đã đi

![Hình 6. Hai con đường từ một chỉ dẫn. Nhờ thừa số tích phân, mỗi chỗ xuất phát có một nghiệm duy nhất, còn hiệu của hai nghiệm cho biết chỗ xuất phát rồi sẽ ra sao.](figs/06-vi.svg)

Đến ngày 40, giáo sư nhổ cọc khỏi tuyết. Thiếu mất chiếc dài nhất. Chiếc cọc ấy đã trượt xuống hồ và nổi thẳng đứng ở đó, một khúc dài nhô lên khỏi mặt nước. Nhưng cọc không đứng yên. Cọc cứ chìm xuống, trồi lên, vượt qua chỗ giữa rồi lại chìm xuống. Từ trước đến nay, một con số lúc đầu là đủ để định ra một nghiệm, và chưa nghiệm nào đi rồi lại về, về rồi lại đi. Chỉ dẫn kiểu gì mới khiến một vật quay trở lại?

## Bí mật toán học

> **Phương trình vi phân tuyến tính cấp một.** Đó là phương trình $y'+p(x)\,y=q(x)$, với $p$ và $q$ là các hàm số liên tục trên một khoảng $I$. Nếu $q=0$ thì phương trình gọi là thuần nhất.
>
> **Định lý.** Cho $x_0$ thuộc $I$ và $P(x)=\int_{x_0}^xp(s)\,ds$. Với mỗi $y_0$ có đúng một nghiệm thỏa mãn $y(x_0)=y_0$. Nghiệm này tồn tại trên cả khoảng $I$, và
> $$y(x)=e^{-P(x)}\left(y_0+\int_{x_0}^xe^{P(s)}q(s)\,ds\right).$$
>
> **Cấu trúc.** Mọi nghiệm có dạng một nghiệm nào đó cộng với $Ce^{-P(x)}$, trong đó $C$ là hằng số tùy ý. Nghiệm nào đó ấy gọi là nghiệm riêng, còn cả họ gọi là nghiệm tổng quát.

Cách đọc các ký hiệu: $p$ là hệ số của $y$, với tuyết là $\frac1{10}$, còn $q$ là phần từ bên ngoài đến, tức là mưa. $P$ cộng dồn $p$ kể từ chỗ xuất phát, nên với tuyết thì $P(t)=\frac t{10}$. Thừa số tích phân $e^{P}$ chính là cốc nước.

*Chứng minh.* Vì $P'=p$, quy tắc đạo hàm của tích cho $(e^Py)'=e^P(y'+py)$. Vậy $y$ là nghiệm khi và chỉ khi $e^Py$ có đạo hàm $e^Pq$. Hàm số này liên tục, nên theo định lý cơ bản của giải tích (Chương 11), các hàm số có đạo hàm ấy là $\int_{x_0}^xe^{P(s)}q(s)\,ds$ cộng một hằng số. Tại $x_0$ ta có $e^{P(x_0)}y_0=y_0$, và điều này xác định hằng số. Phép chia cho $e^P$ luôn được phép, vì $e^P$ không bao giờ bằng 0.

Vậy ở đây nghiệm không chấm dứt giữa chừng, khác với quả cầu tuyết $y'=y^2$ ở truyện 17.3. Phương trình kia không tuyến tính. Nếu $p$ không phải là hằng số thì ta nhìn vào $P$: chỗ xuất phát bị quên khi $P(x)$ trở nên lớn hơn mọi số cho trước.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương trình tuyến tính | Tuyết đang tan, có mưa rơi thêm | Hao theo độ lớn, cộng với phần từ bên ngoài |
| Thừa số tích phân | Cốc nước giúp so tuyết của các ngày | Biến vế trái thành một độ dốc |
| Một nghiệm cộng mọi nghiệm thuần nhất | Hai cánh đồng, mưa biến mất khỏi hiệu | Có một nghiệm là có tất cả |
| Chỗ xuất phát bị quên | Hai cánh đồng mỗi ngày một ít chênh nhau | Liều thuốc ổn định, căn phòng ổn định |
| Chỗ xuất phát được phóng to | Những nút bấc ở truyện 17.1 | Biết khi nào một sai lệch nhỏ sẽ thành lớn |

## Thử nghĩ xem

1. Giải $y'+2y=4$ với $y(0)=0$. Mọi nghiệm cùng tiến về mức nào?
2. Giải $y'-\frac yx=x$ với $x>0$. Dùng thừa số $\frac1x$.
3. Một căn phòng theo thời tiết nhưng chậm hơn: $y'+y=\sin x$. Hãy thử tìm một nghiệm có dạng $a\sin x+b\cos x$. Tại $x=5$, hai nghiệm có chỗ xuất phát khác nhau còn cách nhau được bao nhiêu?

::: {.answers}
**Lời giải.** 1. Với thừa số $e^{2x}$ ta được $(ye^{2x})'=4e^{2x}$, nên $ye^{2x}=2e^{2x}-2$ và $y=2-2e^{-2x}$. Mọi nghiệm tiến về 2. 2. $\left(\frac yx\right)'=\frac{y'}x-\frac y{x^2}=1$, nên $\frac yx=x+C$ và $y=x^2+Cx$. 3. Thay vào ta được $(a-b)\sin x+(a+b)\cos x$, và biểu thức này là $\sin x$ khi $a=\frac12$, $b=-\frac12$. Vậy $y=\frac12(\sin x-\cos x)+Ce^{-x}$. Hiệu của hai nghiệm được nhân với $e^{-x}$, nên tại $x=5$ chỉ còn chưa đến 0,7 phần trăm của hiệu lúc đầu.
:::

## Ghi chú lịch sử

**Người duy nhất trong hai mươi.** Mẹ của Alexis Clairaut sinh hai mươi người con, và chỉ mình ông lớn lên thành người. Cha ông dạy toán ở Paris và tự dạy con ở nhà. Alexis tập đọc bằng cuốn *Cơ sở* của Euclid, và năm 13 tuổi đã đọc một bài về những đường cong mới trước Viện Hàn lâm Paris. Năm 1739 và 1740 ông công bố các công trình về phép tính tích phân. Trong đó ông chứng minh rằng có những thừa số tích phân để giải phương trình vi phân cấp một. Trước đó, ông đã ở Lapland hơn một năm cùng một đoàn thám hiểm đi đo Trái Đất.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Alexis Clairaut", MacTutor History of Mathematics, Đại học St Andrews.*
