---
title: Đường vòng vèo và đường thẳng
form: 2
quote: "Tôi có lạc đâu. Tôi chỉ dài hơn thôi."
by: "Con đường vòng vèo, nói với một ông đang cầm bản đồ"
---

Tờ tính tiền của người khuân vác thứ hai gấp đôi hai lần mới vừa phong bì.

Giáo sư Abel cho rằng đọc sách trên cao thì dễ vào hơn, nên ông thuê đưa hai hòm sách từ chỗ trũng lên đỉnh núi. Nhà gỗ trên núi có một lệ cũ cho việc này: cứ lên một mét thì được một xu, cứ xuống một mét thì trả lại một xu, vì lúc xuống dốc cái hòm kéo người ta đi chứ người ta có phải kéo hòm đâu. Người khuân vác thứ nhất đi thẳng một mạch qua sườn núi và tính 800 xu. Người thứ hai thì ghé đèo phía đông, ghé nhà gỗ, rồi ghé cả đèo phía tây. Tờ tính tiền của anh ta có sáu dòng, thêm dòng thứ bảy là tiền ngắm cảnh.

Anh ta tin chắc mình được nhiều hơn hẳn. Anh ta đã đi tám cây số, còn người kia chưa đến ba.

Người ta cho mời người đọc chong chóng gió đến, vì bác có một cuốn sổ. Bác không xem tờ tính tiền nào cả. Bác hỏi mượn tấm bản đồ.

Đường dài hơn có đem lại nhiều mét độ cao hơn không?

## Những mũi tên của quả núi

Trên bản đồ của nhà gỗ, $x$ là số cây số về phía đông, $y$ là số cây số về phía bắc. Bác đọc chong chóng chưa đến đây bao giờ, và chẳng ai nói cho bác biết một độ cao nào. Nhưng ở mỗi chỗ trên bản đồ có một mũi tên. Ở Chương 4 ta đã vẽ những mũi tên như thế trên sườn dốc và gọi chúng là gradient: mũi tên chỉ về hướng lên dốc gắt nhất, còn độ dài cho biết đi theo hướng ấy thì mỗi cây số lên được bao nhiêu mét. Trên bản đồ này, mũi tên ở $(x;\ y)$ là

$$\left(300(1-x^2);\ 300(1-y^2)\right).$$

Ở nhà gỗ, mũi tên là $(300;\ 300)$. Ở chỗ trũng $(-1;\ -1)$ và ở đỉnh $(1;\ 1)$, mũi tên là $(0;\ 0)$, vì mặt đất ở đó nằm ngang.

Bác coi các mũi tên ấy như một ngọn gió. Gió này không đẩy ai. Nhưng lấy phần mũi tên nằm dọc theo một bước ngắn, nhân với bước ấy, ta được độ cao tăng thêm trong bước ấy. Ai bước ngang mũi tên thì đi dọc đường mức và chẳng lên được mét nào. Vậy cuốn sổ của bác ở đây vẫn dùng được như ở nhà, chỉ khác là sổ ghi số mét.

![Hình 1. Bản đồ của nhà gỗ với các mũi tên, vẽ thu nhỏ, mỗi mũi tên có điểm giữa nằm đúng chỗ của nó. Đường thẳng màu cam, đường đi sáu chặng màu đen.](figs/01-vi.svg)

Chặng đầu của con đường dài đi hai cây số về đông, từ chỗ trũng đến đèo phía đông $(1;\ -1)$. Oliver định gạch ngay chặng ấy đi. Ở chỗ trũng mũi tên bằng 0, ở đèo mũi tên cũng bằng 0, vậy thì lên được gì?

Nhưng ở quãng giữa, mũi tên đâu có bằng 0. Đúng giữa chặng, mũi tên dài 300 và nằm dọc theo đường đi. Trên chặng này $y=-1$, nên mũi tên chỉ còn phần về đông là $300(1-x^2)$. Tổng theo cách tính ở mục 12.2 là

$$\int_{-1}^1300(1-x^2)\,dx=300\left(2-\tfrac23\right)=400.$$

![Hình 2. Chặng đầu. Ở hai đầu mũi tên bằng 0, còn diện tích ở giữa là 400 mét.](figs/02-vi.svg)

Các chặng khác cũng tính như vậy. Chặng nào đi về tây thì đi ngược mũi tên, và số ghi được mang dấu trừ. Khi bác tính xong, Alice gỡ bảng độ cao treo trên tường nhà gỗ xuống, rồi chép vào bên cạnh các số của bác.

| Chặng | Tính từ mũi tên | Độ cao ở cuối chặng |
|---|---:|---:|
| xuất phát từ chỗ trũng $(-1;\ -1)$ | | 800 |
| 1. về đông đến đèo $(1;\ -1)$ | $+400$ | 1200 |
| 2. về bắc đến $(1;\ 0)$ | $+200$ | 1400 |
| 3. về tây đến nhà gỗ $(0;\ 0)$ | $-200$ | 1200 |
| 4. về bắc đến $(0;\ 1)$ | $+200$ | 1400 |
| 5. về tây đến đèo bên kia $(-1;\ 1)$ | $-200$ | 1200 |
| 6. về đông đến đỉnh $(1;\ 1)$ | $+400$ | 1600 |
| cộng lại | $+800$ | |

Giờ đến đường thẳng: $\mathbf r(t)=(t;\ t)$ với $t$ từ $-1$ đến $1$, vận tốc là $(1;\ 1)$. Tích vô hướng là $300(1-t^2)+300(1-t^2)$, và

$$\int_{-1}^1600(1-t^2)\,dt=600\left(2-\tfrac23\right)=800.$$

Mỗi người đúng tám trăm xu. Người thứ hai lên tổng cộng 1200 mét, được 1200 xu. Nhưng anh ta cũng đã xuống 400 mét, và theo lệ thì phải trả lại 400 xu. Còn lại vẫn là 800.

![Hình 3. Độ cao dọc theo hai con đường. Cả hai bắt đầu ở 800 mét và kết thúc ở 1600 mét. Đường dài lên thừa bao nhiêu thì lại xuống bấy nhiêu.](figs/03-vi.svg)

::: {.verse}
**Tờ tính tiền**

| Anh đi ghé đủ hai đèo,
| Tám cây số dốc cheo leo một mình.
| Sổ không tính cảnh hữu tình,
| Hai đầu cao thấp, công bình mà ghi.
:::

## Chỉ còn lại hai độ cao

Đó là may mắn, hay đường nào cũng phải như thế? Dưới bảng độ cao có ghi công thức của người đã đo ngọn núi:

$$h(x;\ y)=1200+300\left(x-\tfrac{x^3}3\right)+300\left(y-\tfrac{y^3}3\right).$$

Độ dốc về đông và độ dốc về bắc của nó đúng là hai số của mũi tên. Giờ ta xem một bước ngắn. Từ nhà gỗ, có người đi 10 mét về đông và 20 mét về bắc, tính theo cây số là bước $(0{,}01;\ 0{,}02)$. Mũi tên cho $300\cdot0{,}01+300\cdot0{,}02=9$ mét. Công thức cho độ cao ở chỗ mới là $1208{,}9991$, tức là lên được $8{,}9991$ mét. Vậy với một bước ngắn, mũi tên cho ta hiệu của hai độ cao, chỉ sai một chút xíu.

Giờ cộng nhiều bước lại. Bước đầu cho độ cao thứ hai trừ độ cao thứ nhất. Bước sau cho độ cao thứ ba trừ độ cao thứ hai. Thế là độ cao thứ hai có mặt một lần với dấu cộng, một lần với dấu trừ, và mất đi. Mọi độ cao ở giữa đường đều bị khử như vậy. Chỉ độ cao cuối cùng và độ cao đầu tiên là không có gì để khử. Với con đường dài thì

$$(1200-800)+(1400-1200)+\dots+(1600-1200)=1600-800.$$

Muốn xóa nốt sai số tí xíu kia, ta dùng vận tốc. Gọi $h$ là độ cao, và $\nabla h$ là mũi tên của độ cao, tức là **gradient**, đọc là "nabla h". Một người đi theo đường $\mathbf r(t)$ thì ở thời điểm $t$ đang ở độ cao $h(\mathbf r(t))$. Quy tắc đạo hàm của hàm hợp ở Chương 5 cho biết độ cao ấy tăng nhanh đến đâu: $\nabla h(\mathbf r(t))\cdot\mathbf r'(t)$. Đó chính là tích mà bác đem cộng. Cộng tốc độ lên cao trong suốt chuyến đi thì theo định lý cơ bản của giải tích ở N1, ta được độ cao lúc cuối trừ độ cao lúc đầu:

$$\int\nabla h\cdot d\mathbf r=h(B)-h(A).$$

Ở đây $A$ là chỗ xuất phát và $B$ là chỗ dừng. Đó là **định lý cơ bản của tích phân đường**, còn gọi là định lý gradient. Ta chỉ dùng hai điều: suốt dọc đường chỗ nào cũng có độ cao, và các độ dốc thay đổi liên tục. Đường có góc gãy cũng không sao, vì ta tính từng khúc trơn, và độ cao ở chỗ gãy lại tự khử.

Nếu chuyến đi kết thúc đúng chỗ xuất phát thì hai độ cao là một, và tổng bằng 0. Lên đến đỉnh, giáo sư mới nhớ ra cặp kính còn để dưới chỗ trũng. Người khuân vác thứ hai xuống lấy theo một lối mới, lên lại theo một lối mới nữa, và tờ tính tiền cho chuyến ấy để trắng.

## Tìm quả đồi đứng sau ngọn gió

Câu hỏi tiếp theo là của bác đọc chong chóng. Ở nhà, bác có cả xấp giấy ghi gió mà không có độ cao nào. Nếu một ngọn gió là mũi tên của một quả đồi, làm sao tìm ra quả đồi ấy?

Bác mang theo một trang, trên đó là ngọn gió $(2xy;\ x^2+3y^2)$. Nếu sau ngọn gió này có một quả đồi $f$, thì độ cao ở $(x;\ y)$ bằng tổng dọc theo một đường bất kỳ đi từ $(0;\ 0)$, vì ta được phép cho chỗ bắt đầu cao 0. Vậy thì cứ chọn một đường dễ tính. Trước hết đi về đông theo trục: ở đó $y=0$, phần gió về đông là $2xy=0$, nên không được gì. Rồi đi về bắc: $x$ đứng yên, $y$ tăng dần, và phần gió về bắc là $x^2+3y^2$. Tích phân từ 0 đến $y$ là

$$f(x;\ y)=x^2y+y^3.$$

![Hình 4. Một đường dễ tính đến (x; y): đi về đông trước, ở đó gió chỉ thổi ngang, rồi đi về bắc.](figs/04-vi.svg)

Vẫn phải thử lại, vì từ nãy đến giờ mọi thứ đều dựa vào một chữ "nếu". Độ dốc về đông của $f$ là $2xy$, độ dốc về bắc là $x^2+3y^2$. Cả hai đều đúng, vậy là có quả đồi thật. Một quả đồi mà chỗ nào cũng cao thêm mười mét thì vẫn có đúng những mũi tên ấy, nên từ gió ta tìm được độ cao, nhưng còn một hằng số cộng thêm được tùy ý chọn. Khi lấy hiệu hai độ cao thì hằng số ấy mất đi.

Hàm số $f$ có $\nabla f=F$ gọi là **hàm thế** của ngọn gió $F$.

Trong lúc đó Oliver đã bắt tay vào một bài khó trên cùng trang giấy: đường $(\cos t;\ t^2)$ với $t$ từ 0 đến $\pi$. Cậu phải tính tích phân của $-2t^2\cos t\sin t+2t(\cos^2t+3t^4)$, và cây bút chì đã mòn mất một nửa. Alice thì chỉ nhìn hai đầu đường. Đường bắt đầu ở $(1;\ 0)$, nơi $f=0$, và dừng ở $(-1;\ \pi^2)$.

| Chỗ | $x^2y$ | $y^3$ | Độ cao $f$ |
|---|---:|---:|---:|
| đầu $(1;\ 0)$ | 0 | 0 | 0 |
| cuối $(-1;\ \pi^2)$ | $\pi^2$ | $\pi^6$ | $\pi^2+\pi^6$ |

Vậy tổng là $\pi^2+\pi^6$, khoảng $971{,}3$. Oliver đặt mẩu bút chì còn lại xuống bàn.

Không phải ngọn gió nào cũng có một quả đồi như vậy. Ở mục 12.2, ngọn gió $(y^2;\ x)$ cho $\frac56$ trên đường này và $\frac{13}{15}$ trên đường kia, tuy hai đường cùng đến một chiếc chong chóng. Nếu có đồi thì cả hai phải bằng cùng một hiệu độ cao. Vậy khỏi mất công đi tìm quả đồi ở đó.

## Cái hòm và chiếc xe trượt

Trọng lượng của cái hòm là một lực thuộc loại này. Lực ấy hướng thẳng xuống dưới và ở đâu cũng như nhau. Cái hòm 10 kilôgam nặng $10\cdot9{,}81=98{,}1$ niutơn. Ai đưa hòm từ chỗ trũng lên đỉnh thì phải thắng trọng lượng ấy, và công bỏ ra là $98{,}1\cdot800=78\,480$ jun, dù đi vòng qua hai đèo hay đi thẳng. Nhà vật lý gọi đó là phần thế năng tăng thêm, và họ tính được chỉ từ hai độ cao, chẳng cần biết đường đi.

Giờ đặt cái hòm lên xe trượt rồi kéo trên mặt tuyết bằng phẳng. Giả sử lực ma sát là 50 niutơn, và dù đi hướng nào thì lực ấy cũng chống lại từng bước. Đi 8 cây số thì mất $50\cdot8000=400\,000$ jun. Đi thẳng $2{,}83$ cây số thì mất khoảng $141\,000$ jun. Ai quay về chỗ cũ thì cũng không được trả lại, mà còn mất thêm lần nữa. Vậy lực ma sát không có hàm thế. Thật ra ở mỗi chỗ cũng chẳng có một mũi tên ma sát cố định, vì người đi quay lại thì mũi tên cũng quay lại.

![Hình 5. Trái: nâng lên cao, công chỉ phụ thuộc hai độ cao. Phải: kéo trên tuyết phẳng, mỗi mét đường lại tốn thêm công.](figs/05-vi.svg)

Người khuân vác thứ hai nghe đoạn này rất chăm chú. Anh ta hỏi có thể đổi lệ của nhà gỗ sang tính theo xe trượt được không.

## Con đường đã đi

![Hình 6. Từ chặng đầu tiên đến hai đầu con đường.](figs/06-vi.svg)

Giáo sư trả cả hai tờ tính tiền, mỗi tờ 800 xu. Dòng thứ bảy thì ông không trả. Nhưng ông để người ta dẫn đi ngắm cảnh, và ngắm đến tận tối.

::: {.verse}
**Những độ cao ở giữa**

| Độ cao nào ở giữa
| Cũng có cộng, có trừ.
| Vào sổ rồi lại xóa,
| Chẳng số nào còn dư.
|
| Đừng hỏi qua mấy dốc,
| Đừng hỏi ghé mấy đèo.
| Xem hai đầu cao thấp
| Là biết tiền công leo.
:::

Vậy là có những ngọn gió quên đường đi, và chúng đến từ những quả đồi. Bác đọc chong chóng lật lại xấp giấy của mình. Trong những ngọn gió ghi ở đó, ngọn nào có đồi đứng sau, và làm sao nhận ra mà không phải đi thử mọi con đường?

## Bí mật toán học

> **Hàm thế.** Cho $F$ là trường vector liên tục trên tập mở $U\subset\mathbb R^n$. Hàm số $f$ có các đạo hàm riêng liên tục trên $U$ và thỏa mãn $\nabla f=F$ gọi là một hàm thế của $F$.
>
> **Định lý.** Nếu $f$ có các đạo hàm riêng liên tục trên $U$ và $\mathbf r:[a;\ b]\to U$ là đường đi trơn từng khúc từ $A$ đến $B$, thì $\int\nabla f\cdot d\mathbf r=f(B)-f(A)$. Với đường khép kín, giá trị ấy bằng 0.
>
> **Lý do.** Trên mỗi khúc trơn, quy tắc đạo hàm của hàm hợp cho $\frac{d}{dt}f(\mathbf r(t))=\nabla f(\mathbf r(t))\cdot\mathbf r'(t)$. Theo định lý cơ bản của giải tích, khúc từ $t_0$ đến $t_1$ cho $f(\mathbf r(t_1))-f(\mathbf r(t_0))$. Khi cộng mọi khúc, các giá trị ở chỗ nối tự khử.

Ký hiệu $U\subset\mathbb R^n$ nghĩa là $U$ là một phần của không gian mà mỗi chỗ có $n$ tọa độ, còn chữ "mở" nghĩa là quanh mỗi chỗ của $U$ vẫn còn một khoảng nằm trong $U$. Cả con đường phải nằm trong $U$, nơi có hàm thế. Trong vật lý người ta thường lấy $-f$ và gọi đó là thế năng, để lực chỉ về phía thế năng giảm.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Mũi tên nhân bước đi ra số mét lên được | 10 mét về đông, 20 mét về bắc, lên 9 mét | Cộng quả đồi như cộng gió |
| $\int\nabla h\cdot d\mathbf r=h(B)-h(A)$ | Hai người khuân vác, mỗi người 800 xu | Thay tích phân bằng hai độ cao |
| Đường khép kín, tổng bằng 0 | Cặp kính bỏ quên | Biết ngay kết quả của một chuyến đi vòng |
| Hàm thế | Đi về đông trước, rồi về bắc | Tìm quả đồi từ ngọn gió |
| Cộng thêm một hằng số | Quả đồi cao thêm mười mét | Chọn chỗ cao 0 ở đâu cho tiện |
| Lực ma sát không có hàm thế | Chiếc xe trượt trên tuyết phẳng | Biết định lý không giúp được ở đâu |

## Thử nghĩ xem

1. Trong ngọn gió $(y;\ x)$, có người đi từ $(1;\ 2)$ đến $(3;\ 4)$ theo một con đường nhiều khúc quanh. Người ấy được bao nhiêu?
2. Trên bản đồ của nhà gỗ, có người đi từ nhà gỗ lên đỉnh, rồi sang đèo $(1;\ -1)$, rồi về nhà gỗ. Ba tổng là những số nào, và cộng lại bằng mấy?
3. Với số $c$ nào thì ngọn gió $(x^2+cy;\ x)$ có thể có một quả đồi?

::: {.answers}
**Lời giải.** 1. Quả đồi là $f=xy$, vì hai độ dốc của $f$ là $y$ và $x$. Vậy người ấy được $3\cdot4-1\cdot2=10$. 2. Các độ cao lần lượt là 1200, 1600, 1200 và 1200, nên ba tổng là $+400$, $-400$ và $0$, cộng lại bằng 0. 3. Độ dốc về bắc là $x$, nên độ cao là $xy$ cộng với một phần chỉ phụ thuộc $x$. Độ dốc về đông của nó là $y$ cộng với một phần không chứa $y$. Vậy $c$ phải bằng 1, và $f=\frac{x^3}3+xy$ là một quả đồi như thế.
:::

## Ghi chú lịch sử

**Chiếc đinh trên tường.** Trong cuốn sách về hai ngành khoa học mới, Galileo treo một viên bi chì vào sợi dây dài bốn đến sáu foot, trước một bức tường. Ta nâng viên bi lên ngang một vạch kẻ trên tường rồi thả ra. Viên bi lao qua chỗ thấp nhất rồi lên đến đúng vạch ấy ở phía bên kia, chỉ hụt một chút do không khí và sợi dây. Sau đó Galileo đóng một chiếc đinh vào tường để sợi dây vướng lại ở giữa chừng. Từ đó viên bi phải đi lên theo một cung tròn hẹp hơn nhiều. Vậy mà viên bi vẫn dừng đúng ở vạch, dù đinh đóng chỗ nào, miễn là đừng thấp quá. Sợi dây cũng kéo viên bi, nhưng luôn kéo vuông góc với đường đi nên không cho thêm gì. Chỉ còn trọng lượng, mà với trọng lượng thì tổng chỉ tùy vào hai độ cao. Định lý của ta đã được vẽ trên tường như thế, từ khi chưa ai có tích phân.

*Nguồn: Galileo Galilei, "Dialogues Concerning Two New Sciences", bản dịch của H. Crew và A. de Salvio, 1914, Ngày thứ ba.*
