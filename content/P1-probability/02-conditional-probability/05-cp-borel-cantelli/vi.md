---
title: Rồi sẽ có hay không bao giờ nữa
form: 2
quote: "Đã khép. Đã khép. Đã khép. Chưa khép. Riêng tập này thì tôi thôi không gọt bút chì nữa."
by: "Viên thư ký tòa án, trước kệ hồ sơ cuối cùng"
---

Thứ gì đã xuống hầm của tòa án thì không bao giờ trở lên, nên viên thư ký chỉ cất xuống đó những gì ông đã chắc. Hôm thứ tư, ông kẹp dưới nách tập hồ sơ về hai con xúc xắc. Tập này thì dễ. Khách sạn đã cho hai con xúc xắc đi nghỉ mát, và thế vào chỗ chúng là một tờ thông báo.

*Bắt đầu từ tối nay: hai trò chơi không cần xúc xắc. Tối nào cũng chơi, chơi mãi mãi. Ai tìm được vàng thì được mời bữa sáng. Ai không tìm được thì lau khô một cái tách.*

Trò bên trái có một cái bát. Tối thứ nhất trong bát có một quả bóng, quả ấy bằng vàng. Tối thứ hai có hai quả, một quả vàng. Tối thứ ba có ba quả, cũng một quả vàng. Người chơi nhắm mắt lấy ra một quả. Trò bên phải có một tấm bảng. Tối thứ nhất bảng có một ô, ô ấy màu vàng. Tối thứ hai bảng có hai hàng, mỗi hàng hai ô, tối thứ ba có ba hàng, mỗi hàng ba ô, và bao giờ cũng chỉ có một ô vàng. Người chơi rút thăm để lấy một hàng và một cột. Đến tối thứ hai mươi thì bảng sẽ có $400$ ô, nên khách sạn đã sang hỏi mượn trước bức tường nhà bên cạnh.

![Hình 1. Hai trò chơi vào các tối thứ 1, 2, 3 và 10. Bao giờ cũng chỉ có một chỗ vàng.](figs/01-vi.svg)

Ông quan tòa định tối nào cũng chơi cả hai trò. Viên thư ký lấy hai tập hồ sơ mới, đề "Bát" lên một tập, "Bảng" lên tập kia, rồi dừng bút. Bao giờ thì khép lại được? Ông cần một buổi tối mà từ đó về sau quan tòa không bao giờ trúng nữa.

| Tối thứ | 1 | 2 | 10 | 100 | n |
|---|---:|---:|---:|---:|---:|
| Xác suất trúng ở bát | 1 | 1/2 | 1/10 | 1/100 | 1/n |
| Xác suất trúng ở bảng | 1 | 1/4 | 1/100 | 1/10 000 | 1/n² |

Cả hai xác suất đều nhỏ dần về $0$. Bạn đoán thế nào? Phần lớn mọi người nói rằng trò nào rồi cũng đến ngày hết trúng, chỉ là bảng hết sớm hơn. Oliver cũng nói vậy. Rồi cậu lấy thăm bỏ vào mũ và chơi thử trước cả hai trò, đủ $200$ tối, và làm lại từ đầu mười hai lượt.

![Hình 2. Mười hai lượt chơi thử, mỗi lượt 200 tối, với từng trò. Mỗi chấm là một lần trúng. Đây là hình minh họa, tạo bằng máy với một điểm xuất phát cố định, nó không chứng minh điều gì.](figs/02-vi.svg)

Ở bảng, các chấm tắt rất sớm. Ở bát, chúng thưa dần, nhưng đây đó vẫn hiện ra một chấm, có lượt còn trúng ở tối thứ $196$. Về sau có tắt hẳn không? Không hình nào trả lời được, vì hình nào cũng phải dừng ở một chỗ.

## "Mãi vẫn còn" nghĩa là gì?

Trước hết viên thư ký cần một câu chính xác để ghi ngoài bìa. "Quan tòa hay trúng" thì không dùng được. Trúng một nghìn lần là nhiều, nhưng một nghìn lần vẫn có thể có lần cuối, và sau lần ấy thì hồ sơ khép lại.

Alice bảo hãy hình dung một cuốn sổ, mỗi tối một trang. Việc trúng **xảy ra vô số lần** nếu bạn mở sổ ở trang nào cũng được, mà lật tiếp về sau vẫn gặp thêm một lần trúng. Điều ngược lại là: có một trang mà từ đó về sau không còn lần trúng nào. Khi ấy chỉ có hữu hạn lần trúng, có thể là hai, có thể là một triệu, và trong đó có một lần là lần cuối.

![Hình 3. Hai cuốn sổ ghi các buổi tối. Ở cuốn trên, sau trang nào cũng còn một lần trúng. Ở cuốn dưới có một lần trúng cuối cùng.](figs/03-vi.svg)

Gọi $A_n$ là biến cố "tối thứ $n$ trúng". Khi ấy "xảy ra vô số lần" được viết như sau:

$$\bigcap_{m\ge1}\,\bigcup_{n\ge m}A_n.$$

Dấu hợp lớn nói: có một lần trúng ở tối thứ $m$ hoặc ở một tối sau đó. Dấu giao lớn nói: và điều ấy đúng với mọi $m$. Đây chính là câu chuyện cuốn sổ, chép lại bằng ký hiệu. Trong sách, biến cố này còn có tên là **giới hạn trên** của dãy biến cố.

::: {.verse}
**Mãi vẫn còn**

| Nghìn lần trúng, vẫn có ngày
| Trúng lần chót, để từ nay thôi chờ.
| Còn như vô số: mỗi tờ
| Lật qua, sau đó có giờ trúng thêm.
:::

## Tấm bảng

Ta xét tấm bảng trước. Vào tối thứ $100$, ta hỏi: khả năng quan tòa còn trúng ở đây lần nào nữa là bao nhiêu? Ông có thể trúng tối thứ $101$, hoặc tối thứ $102$, hoặc cả hai tối. Nếu cứ cộng xác suất của mọi buổi tối về sau thì có những trường hợp bị tính hai lần. Vậy tổng ấy có thể quá lớn, nhưng không bao giờ quá nhỏ:

$$\mathbb P(\text{còn trúng sau tối thứ }100)\le\frac1{101^2}+\frac1{102^2}+\frac1{103^2}+\cdots$$

Cái tổng không có điểm dừng này lớn chừng nào? Có một mẹo nhỏ để đo. Trong $\frac1{101^2}$, ta giảm một thừa số ở mẫu đi một chút, phân số liền lớn lên một chút:

$$\frac1{101\cdot101}<\frac1{100\cdot101}=\frac1{100}-\frac1{101}.$$

Số tiếp theo nhỏ hơn $\frac1{101}-\frac1{102}$, số sau nữa nhỏ hơn $\frac1{102}-\frac1{103}$. Khi cộng lại, phần nào vừa bị trừ đi thì được trả lại ngay. Có cộng bao lâu đi nữa, ta vẫn ở dưới $\frac1{100}$.

![Hình 4. Các đoạn giữa 1, 1/2, 1/3, 1/4 lấp đầy một dải dài 1. Trong mỗi đoạn đều đủ chỗ cho xác suất của một buổi tối ở bảng.](figs/04-vi.svg)

Vậy sau tối thứ $100$, xác suất để quan tòa còn trúng ở bảng là dưới $\frac1{100}$. Cũng như thế, sau tối thứ $1000$ nó dưới $\frac1{1000}$, và sau tối thứ $m$ nó dưới $\frac1m$. Giờ quay lại chuyện vô số lần. Muốn thế thì phải còn lần trúng sau tối thứ $100$, sau tối thứ $1000$, sau mọi buổi tối. Vậy xác suất của biến cố này nhỏ hơn $\frac1{100}$, nhỏ hơn $\frac1{1000}$, nhỏ hơn mọi $\frac1m$. Chỉ còn số $0$ là vừa. **Hầu chắc chắn**, tức là với xác suất $1$, ở bảng có một lần trúng cuối cùng.

Trong lập luận này ta chỉ dùng một điều: xác suất của tất cả các buổi tối cộng lại là một số hữu hạn. Khi ấy phần còn lại sau tối thứ $m$ nhỏ đến đâu tùy ý, miễn là $m$ đủ lớn. Tập N1 gọi phần ấy là đuôi của tổng. Đó là **bổ đề Borel-Cantelli thứ nhất**: nếu tổng các xác suất hữu hạn thì hầu chắc chắn chỉ có hữu hạn biến cố xảy ra. Không ai hỏi các buổi tối có độc lập hay không, vì cộng dư ra thì trường hợp nào cũng được phép.

## Cái bát

Với cái bát thì cách cộng ấy không cho ta biết gì. Từ tối thứ $101$ đến tối thứ $200$ là một trăm buổi tối, mỗi tối có xác suất ít nhất $\frac1{200}$. Cộng lại đã được ít nhất $\frac12$. Hai trăm buổi tối tiếp theo lại góp thêm ít nhất $\frac12$, bốn trăm buổi tối sau đó cũng vậy. Tổng $1+\frac12+\frac13+\frac14+\cdots$ vượt qua mọi con số.

Nhưng tổng vô hạn chưa phải là trúng. Xác suất không bao giờ quá $1$, nên cái tổng ấy chỉ báo rằng ước lượng như vậy là quá thô. Phải có cách khác, và ta đã biết nó từ chiếc áo choàng hai mươi tư cúc: tính theo kiểu trượt.

Muốn thế phải giả thiết một điều. Tối nào bóng cũng được xáo lại, và không buổi tối nào biết gì về buổi tối khác. Các buổi tối độc lập, nên ta được phép nhân. Tối thứ $101$ quan tòa trượt với xác suất $\frac{100}{101}$, tối thứ $102$ với $\frac{101}{102}$, và cứ thế. Ông trượt suốt từ tối thứ $101$ đến tối thứ $N$ với xác suất

$$\frac{100}{101}\cdot\frac{101}{102}\cdot\frac{102}{103}\cdots\frac{N-1}{N}=\frac{100}{N}.$$

Mỗi số trên tử gặp lại chính nó dưới mẫu của phân số liền trước, và hai số ấy rút gọn cho nhau. Chỉ còn số đầu và số cuối.

| Không trúng từ tối 101 đến tối thứ | 200 | 1000 | 10 000 | 1 000 000 |
|---|---:|---:|---:|---:|
| Xác suất | 1/2 | 1/10 | 1/100 | 1/10 000 |

![Hình 5. Xác suất để cái bát không cho lần trúng nào kể từ tối thứ 100. Số thứ tự của buổi tối gấp đôi thì xác suất còn một nửa.](figs/05-vi.svg)

"Sau tối thứ $100$ không bao giờ trúng nữa" còn khó xảy ra hơn mọi số trong bảng, nên nó có xác suất $0$. Thay $100$ bằng một tối thứ $m$ bất kỳ, phép tính ấy cho $\frac mN$, cũng dần về $0$. Vậy viên thư ký cứ việc hỏi về tối thứ nhất, tối thứ hai, về từng tối một: "Đó là lần cuối rồi chứ?" Lần nào xác suất cũng là $0$, và một dãy toàn số $0$ thì có tổng bằng $0$. Hầu chắc chắn việc trúng ở bát không bao giờ dứt. Chỉ là mỗi lần lại phải chờ lâu hơn.

## Khi nào thì được như thế?

Các phân số của cái bát rút gọn đẹp như vậy là vì chúng tình cờ là những phân số ấy. Với các xác suất khác, ta cần đường cong $e^{-x}$ của tập N1. Đường thẳng $1-x$ chạm vào nó tại $0$. Ở mọi chỗ khác đường thẳng nằm bên dưới, vì đường cong lúc nào cũng uốn lên trên. Vậy

$$1-x\le e^{-x}\quad\text{với mọi số }x.$$

Nếu các biến cố có xác suất $p_1,p_2,p_3$ và cứ thế, lại độc lập, thì xác suất để không biến cố nào từ thứ $m+1$ đến thứ $N$ xảy ra là

$$(1-p_{m+1})\cdots(1-p_N)\le e^{-(p_{m+1}+\cdots+p_N)}.$$

Khi tổng trên số mũ vượt qua mọi con số thì vế phải dần về $0$. Đó là **bổ đề Borel-Cantelli thứ hai**: nếu các biến cố độc lập và tổng các xác suất của chúng vô hạn thì hầu chắc chắn có vô số biến cố xảy ra.

![Hình 6. Đường thẳng 1 - x không bao giờ vượt lên trên đường cong e mũ -x. Chúng chạm nhau tại 0.](figs/06-vi.svg)

::: {.verse}
**Cộng lại mà xem**

| Mỗi đêm một nhỏ, một thưa,
| Nhìn riêng từng số thì chưa biết gì.
| Cộng dồn các số lại đi:
| Có trần chặn ở trên thì phải ngưng.
|
| Còn như vượt hết mọi chừng,
| Đêm đêm độc lập, xin đừng khép trang.
| Trúng rồi, sẽ lại gặp vàng,
| Có điều chẳng biết phải sang đêm nào.
:::

Có phải chữ "độc lập" chỉ thêm vào cho giáo sư Abel vui lòng không? Chính khách sạn đã cho câu trả lời. Ở đó có một anh bồi lười, không thích ngồi đếm bóng. Để đỡ việc, tối đầu tiên anh bốc một số duy nhất trong khoảng từ $0$ đến $1$, chỗ nào cũng dễ trúng như nhau, rồi bỏ mẩu giấy vào túi. Tối thứ $n$, người chơi trúng nếu số trên mẩu giấy nhỏ hơn $\frac1n$.

Tờ thông báo vẫn đúng: tối thứ $n$ xác suất trúng là $\frac1n$, hệt như ở bát, và tổng vẫn vô hạn. Nhưng giả sử mẩu giấy ghi $0{,}03$. Khi ấy người chơi trúng từ tối thứ $1$ đến tối thứ $33$, vì $\frac1{33}$ còn lớn hơn $0{,}03$. Tối thứ $34$ thì trượt, và từ đó trượt mãi, vì $\frac1n$ chỉ có nhỏ đi. Mẩu giấy ghi số nào cũng vậy, chỉ trừ số $0$, mà bốc đúng số $0$ thì có xác suất $0$. Hầu chắc chắn có một lần trúng cuối cùng.

![Hình 7. Một mẩu giấy định đoạt mọi buổi tối. Với số 0,03 thì sau tối thứ 33 là hết trúng.](figs/07-vi.svg)

| Trò chơi | Tổng các xác suất | Các tối có độc lập không? | Việc trúng |
|---|---|---|---|
| Bảng | hữu hạn | không cần biết | hầu chắc chắn có lần cuối |
| Bát, tối nào cũng xáo lại | vô hạn | có | hầu chắc chắn xảy ra vô số lần |
| Mẩu giấy của anh bồi lười | vô hạn | không | hầu chắc chắn có lần cuối |

## Con đường đã đi

![Hình 8. Từ một tập hồ sơ không khép được đến một cái tổng quyết định tất cả.](figs/08-vi.svg)

Giờ thì viên thư ký đã biết phải ghi gì. Trên tập "Bảng": "Khép lại sau tối thứ $100$. Xác suất nhầm: dưới $\frac1{100}$." Trên tập "Bát" ông không ghi gì, và đặt nó cạnh lọ mực, nơi nó sẽ nằm mãi.

Ông nghĩ lâu nhất về mẩu giấy. Tối nào bát và mẩu giấy cũng có xác suất như nhau, vậy mà một bên có lần cuối, một bên thì không. Vậy biết mình nhìn thấy gì vẫn chưa đủ. Phải biết điều nhìn thấy đã xảy ra bằng cách nào. Đúng lúc ấy, như thể chỉ đợi câu này, một vụ mới gõ cửa. Vụ này có một bữa sáng, ba cánh cửa, và hai người, người nào cũng tin chắc là mình đúng. Họ đã quên hỏi điều gì?

## Bí mật toán học

> **Xảy ra vô số lần:** các biến cố $A_1,A_2,\dots$ xảy ra vô số lần nếu với mọi $m$ vẫn còn một $n\ge m$ mà $A_n$ xảy ra. Viết bằng ký hiệu: $\bigcap_{m\ge1}\bigcup_{n\ge m}A_n$. Điều ngược lại là chỉ có hữu hạn biến cố xảy ra.
>
> **Bổ đề Borel-Cantelli thứ nhất:** nếu $\sum_{n}\mathbb P(A_n)$ hữu hạn thì hầu chắc chắn chỉ có hữu hạn $A_n$ xảy ra.
>
> **Bổ đề Borel-Cantelli thứ hai:** nếu các $A_n$ độc lập và $\sum_{n}\mathbb P(A_n)$ vô hạn thì hầu chắc chắn có vô số $A_n$ xảy ra.

Hãy đọc $\sum_n\mathbb P(A_n)$ là "xác suất của mọi buổi tối, cộng lại". Bổ đề thứ nhất không cần độc lập. Bổ đề thứ hai thì cần, mẩu giấy đã cho thấy điều đó. "Hầu chắc chắn" nghĩa là "với xác suất $1$", và không bổ đề nào cho biết lần trúng cuối cùng hay lần trúng kế tiếp rơi vào tối nào.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Xảy ra vô số lần | Cuốn sổ, sau trang nào cũng còn một lần trúng | Nói cho đúng thế nào là "mãi vẫn còn" |
| Tổng hữu hạn | Tấm bảng, và cái đuôi dưới 1/m | Khép một tập hồ sơ |
| Tổng vô hạn và độc lập | Cái bát, và 100/N | Biết rằng một việc sẽ luôn trở lại |
| Không độc lập | Một mẩu giấy cho mọi buổi tối | Kiểm tra trước khi dùng bổ đề thứ hai |

## Thử nghĩ xem

1. Ở trò chơi thứ ba, tối thứ $n$ trúng với xác suất $\frac1{2^n}$. Xác suất còn trúng sau tối thứ $10$ nhiều nhất là bao nhiêu? Việc trúng có dừng không?
2. Ở trò chơi thứ tư, tối thứ $n$ trúng với xác suất $\frac1{\sqrt n}$, và các buổi tối độc lập. Việc trúng có dừng không?
3. Một con khỉ gõ máy chữ có $26$ chữ cái. Chữ nào cũng có xác suất như nhau, và không lần gõ nào biết gì về lần khác. Hãy cắt dãy chữ thành từng nhóm bốn chữ. Xác suất để một nhóm là chữ MATH là bao nhiêu? Chữ ấy có xuất hiện vô số lần không?

::: {.answers}
**Lời giải.** 1. Nhiều nhất là $\frac1{2^{11}}+\frac1{2^{12}}+\cdots=\frac1{2^{10}}=\frac1{1024}$. Tổng hữu hạn, nên hầu chắc chắn có một lần trúng cuối cùng. 2. Không. $\frac1{\sqrt n}$ không nhỏ hơn $\frac1n$, nên tổng cũng vô hạn, mà các buổi tối độc lập. Hầu chắc chắn việc trúng không bao giờ dứt. 3. Có $26^4=456\,976$ nhóm bốn chữ khác nhau, nên mỗi nhóm là MATH với xác suất $\frac1{456\,976}$. Số này không nhỏ đi, và cộng nó mãi thì tổng vượt qua mọi con số. Các nhóm lại độc lập. Vậy hầu chắc chắn MATH xuất hiện vô số lần. Chỉ cần một con khỉ kiên nhẫn.
:::

## Ghi chú lịch sử

**Người dò lại những ngôi sao của Dante.** Hai bổ đề được gọi theo tên Émile Borel và Francesco Paolo Cantelli. Cantelli không bắt đầu bằng xác suất. Thoạt đầu ông làm việc ở đài thiên văn Palermo. Tại đó ông xem xét vị trí các ngôi sao mà Dante nhắc đến trong *Thần khúc*, để biết chúng hợp với năm 1300 hay năm 1301. Kết quả nghiêng về năm 1301. Về sau ông chuyển sang thống kê và toán học bảo hiểm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Francesco Paolo Cantelli", MacTutor History of Mathematics, Đại học St Andrews.*

**Khỉ thật thì gõ gì.** Năm 2003, sinh viên và giảng viên ở Plymouth đặt một máy tính vào chuồng của sáu con khỉ ở vườn thú Paignton. Elmo, Gum, Heather, Holly, Mistletoe và Rowan có nó trong một tháng. Chúng làm hỏng một phần cái máy và gõ được năm trang, phần lớn là chữ s. Về cuối còn có thêm các chữ A, J, L và M. Không tìm thấy từ nào cả. Vậy trong câu hỏi 3, giả thiết "chữ nào cũng có xác suất như nhau" là nói về một con khỉ trên giấy.

*Nguồn: "No words to describe monkeys' play", BBC News, ngày 9 tháng 5 năm 2003.*
