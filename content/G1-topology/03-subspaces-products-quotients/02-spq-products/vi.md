---
title: Khi hai thế giới kết hợp
form: 2
quote: "Quý khách muốn chọn nhiệt độ cho bao nhiêu thùng cũng được, miễn là có lúc chọn xong."
by: "Giấy dán trên máy làm kem"
---

Tiệm kem ở quảng trường Topolia có ba vị kem, hai kiểu ốc quế và một quan điểm: người nào vội thì không nên ăn kem. Khách xếp hàng đều đồng ý. Họ mang sẵn ghế theo.

Oliver lấy kem sô cô la trong ốc quế nhọn. Cô bé Alice lấy kem dâu trong ốc quế hình cốc. Ông Möbius có tật hễ thấy kệ hàng là đếm, nên ông hỏi chủ tiệm có bao nhiêu cách bán một viên kem. "Sáu," chủ tiệm đáp. "Mà ông có ba vị kem và hai kiểu ốc quế," ông Möbius nói. Trông ông hài lòng như ráp tay áo một lần là khít.

![Hình 1. Mỗi phần kem là một cặp: một vị kem và một kiểu ốc quế. Ba và hai cho sáu cặp.](figs/01-vi.svg)

Từ hai tập $X$ và $Y$ ta làm được một tập mới. Mỗi điểm của tập ấy là một cặp $(x;y)$, với $x$ lấy trong $X$ và $y$ lấy trong $Y$. Tập mới gọi là **tích** của hai tập, viết là $X\times Y$. Với kem và ốc quế thì câu chuyện dừng ở đó. Nhưng một thế giới ở Topolia không chỉ có điểm. Còn phải có bản danh sách các tập mở, tức là những vùng mà ai ở trong cũng còn chút chỗ trống quanh mình. Nếu $X$ và $Y$ là hai thế giới, mỗi bên có danh sách của mình, thì lân cận của một cặp là gì?

## Con kiến và con bọ rùa

Con kiến trong vườn đã bám cổ áo Oliver đi theo, còn trong đĩa dâu có một con bọ rùa. Giáo sư Abel đặt lên bàn hai sợi dây, sợi nào cũng ghi từ 0 đến 1, rồi giao cho mỗi con một sợi. Con kiến đứng ở $0{,}35$, con bọ rùa ở $0{,}65$.

Hai con vật trên hai sợi dây, một lúc trông cả hai thì mệt. Alice bèn vẽ hai sợi dây vuông góc với nhau rồi chấm một điểm duy nhất ở $(0{,}35;\ 0{,}65)$. Chỉ một điểm ấy là biết chỗ của cả hai con. Kiến bò thì điểm chạy sang trái hoặc sang phải. Bọ rùa bò thì điểm chạy lên hoặc xuống. Tất cả các điểm như thế phủ kín một hình vuông.

![Hình 2. Một điểm của hình vuông cho biết chỗ của cả hai con vật. Bóng của điểm ấy trên mỗi cạnh là chỗ của một con.](figs/02-vi.svg)

"Con nào cũng sống trong một chiều," Oliver nói, "mà gộp lại thì thành hai chiều." Đường về cũng dễ. Rọi đèn từ trên xuống, bóng của điểm trên cạnh dưới là chỗ của con kiến. Rọi đèn từ bên cạnh thì thấy chỗ của bọ rùa. Hai cái bóng ấy là hai ánh xạ, $p_1(x;y)=x$ và $p_2(x;y)=y$, gọi là hai **phép chiếu**.

## Hai dải gặp nhau

Trong hình vuông, những tập nào nên được gọi là mở? Khi điểm chạy êm, không nhảy cóc, thì hai con vật cũng không được nhảy cóc, nên ít nhất ta phải đòi hai phép chiếu liên tục. Nghĩa là: những điểm rơi vào một tập mở lúc nào cũng hợp thành một tập mở. Ta lấy một tập mở $U$ trên sợi dây của kiến. Những điểm mà kiến ở trong $U$, còn bọ rùa ở đâu cũng được, hợp thành một dải đứng, và dải ấy phải là tập mở. Cũng như thế, mỗi tập mở $V$ của bọ rùa cho một dải ngang.

Phần còn lại thì ba luật của tô pô lo. Phần chung của hai tập mở là một tập mở. Một dải đứng và một dải ngang gặp nhau ở một hình chữ nhật, đó là $U\times V$. Thợ dệt cũng làm đúng như vậy, một sợi dọc, một sợi ngang.

![Hình 3. Dải phía trên U và dải bên cạnh V gặp nhau ở hình chữ nhật mở U × V. Các cạnh nét đứt không thuộc về hình.](figs/03-vi.svg)

Gộp các tập mở thì được một tập mở, nên mọi hợp của các hình chữ nhật cũng phải có tên trong danh sách. Đến đây là dừng được, vì các hợp ấy đã theo đủ ba luật. Hợp của nhiều hợp vẫn là một hợp. Còn hai hợp thì gặp nhau ở những chỗ một hình chữ nhật bên này gặp một hình chữ nhật bên kia, và chỗ nào như thế cũng lại là một hình chữ nhật. Danh sách này là **tô pô tích**. Trong các danh sách làm cho hai phép chiếu liên tục, đây là danh sách ngắn nhất. Bạn không cần học thuộc, vì mọi thứ trong đó đều do hai dải kia mà ra.

Nhiều người tưởng tập mở nào của hình vuông cũng là một hình chữ nhật như thế. Thật ra hình chữ nhật chỉ là viên gạch. Hãy lấy một cái ao tròn, không kể bờ ao. Oliver muốn lát kín ao bằng gạch chữ nhật, và cậu đặt viên gạch vuông lớn nhất có thể đặt lọt. Viên ấy phủ chừng 64 phần trăm mặt ao. Cậu lấp các khe hở bằng gạch nhỏ hơn, rồi lấp các khe mới bằng gạch nhỏ hơn nữa. Hữu hạn viên thì không bao giờ xong, vì sát bờ tròn thế nào cũng còn một khe mỏng. Nhưng một tập mở được phép là hợp của bao nhiêu viên gạch cũng được. Điểm nào trong ao cũng cách bờ một chút, nên quanh điểm ấy đặt lọt một viên gạch. Gộp hết những viên gạch ấy lại, ta được đúng cái ao.

![Hình 4. Gạch năm cỡ lát trong một cái ao tròn. Viên lớn nhất phủ chừng 64 phần trăm. Những khe còn lại chờ gạch nhỏ hơn, mãi không hết.](figs/04-vi.svg)

Điều đó cũng thấy được trong một thế giới bé đến mức viết vừa lên vỏ ốc quế. Thế giới ấy có hai điểm $a$, $b$ và ba tập mở: tập rỗng, $\{a\}$ và $\{a;b\}$. Ai xin một lân cận của $b$ thì phải nhận luôn cả $a$. Nhân thế giới này với chính nó, ta được bốn cặp và sáu tập mở.

| Tập mở của tích | Gồm những cặp nào | Có phải hình chữ nhật không? |
|---|---|---|
| tập rỗng | không cặp nào | có, $\varnothing\times\varnothing$ |
| một góc | $(a;a)$ | có, $\{a\}\times\{a\}$ |
| một dải | $(a;a),\ (a;b)$ | có, $\{a\}\times\{a;b\}$ |
| dải kia | $(a;a),\ (b;a)$ | có, $\{a;b\}\times\{a\}$ |
| gộp hai dải | $(a;a),\ (a;b),\ (b;a)$ | không |
| cả thế giới | cả bốn cặp | có, $\{a;b\}\times\{a;b\}$ |

![Hình 5. Sáu tập mở của tích nhỏ, trong đó ab là cặp (a; b). Tập thứ năm là hợp của hai dải, không hình chữ nhật nào bằng tập ấy.](figs/05-vi.svg)

## Mỗi mắt trông một con

Làm như vậy được ích gì? Giả sử cả hai con vật cùng bò, và điểm của chúng chạy trong hình vuông. Điểm ấy có chạy liền một mạch, không nhảy cóc không? Bạn chẳng cần nhìn điểm ấy. Một mắt trông con kiến, mắt kia trông bọ rùa là đủ. Điểm ở trong hình chữ nhật $U\times V$ đúng vào những lúc kiến ở trong $U$ và bọ rùa ở trong $V$. Những lúc kiến ở trong $U$ hợp thành một tập mở của thời gian, những lúc bọ rùa ở trong $V$ cũng thế, nên những lúc chung của cả hai cũng hợp thành một tập mở. Vậy một ánh xạ đi vào một tích là liên tục khi và chỉ khi từng tọa độ của nó liên tục. Với một nghìn con vật cũng thế.

Hai phép chiếu còn được thêm một điều. Bóng của một tập mở là một tập mở, vì bóng của viên gạch $U\times V$ là $U$, và bóng của nhiều viên gạch là hợp các bóng của chúng. Oliver suy ra ngay rằng bóng của tập đóng thì đóng. Giáo sư Abel lấy khăn giấy, vẽ lên đó đường cong $xy=1$. Đường cong chạy mãi dọc theo hai trục mà không bao giờ chạm vào trục nào. Đây là một tập đóng của mặt phẳng, vì điểm nào ở ngoài đường cong cũng có một khoảng trống quanh mình không dính đến đường cong. Còn bóng của đường cong trên trục ngang? Tại $x=0{,}01$, đường cong ở tận độ cao $100$, nhưng vẫn có mặt. Chỉ riêng tại $x=0$ là không có gì. Cái bóng là cả trục số bỏ đi điểm 0, và tập ấy không đóng.

![Hình 6. Đường cong xy = 1 đóng trong mặt phẳng. Bóng của đường cong là trục số bỏ đi điểm 0, và cái bóng ấy không đóng.](figs/06-vi.svg)

Với bao đóng thì mọi chuyện êm hơn. Muốn lấy bao đóng của một hình chữ nhật, cứ lấy bao đóng từng chiều: bao đóng của hình vuông không kể cạnh là hình vuông kể cả cạnh, $\overline{(0;1)\times(0;1)}=[0;1]\times[0;1]$.

## Mỗi thùng một điều ước

Phía sau tiệm là chiếc máy làm kem mới của chủ tiệm. Máy có vô số thùng, đánh số 1, 2, 3, cứ thế mãi, nhưng chỉ có một cái cần gạt. Đặt cần ở $t$ độ thì thùng nào cũng về $t$ độ. Trạng thái của máy là một dãy vô hạn $(x_1;x_2;x_3;\dots)$, mỗi thùng một nhiệt độ. Đó là một điểm trong tích của vô số trục số.

Chủ tiệm mời Oliver cho biết cậu thích kem thế nào. Khách có thể ước cho một thùng, chẳng hạn: thùng 1 phải lệch khỏi 0 chưa đến một độ. Oliver nghĩ thầm, tích của hai thế giới thì ước cho cả hai, còn tích vô hạn thì phải ước cho tất cả. Thế là cậu bắt đầu đọc. Thùng 1, lệch khỏi 0 chưa đến 1 độ. Thùng 2, chưa đến $\frac12$. Thùng 3, chưa đến $\frac13$. Thùng $n$, chưa đến $\frac1n$.

::: {.verse}
**Đơn đặt kem dài vô tận**

| Thùng đầu: dưới một độ thôi,
| Thùng hai: một nửa, rồi ngồi đếm ra.
| Phần ba xin để thùng ba,
| Phần tư thùng bốn, cứ đà ấy thôi.
| Ông hàng khẽ nhích cần rồi:
| Lệch đi một tí, có nơi lại phiền.
| Phẩy ba, thùng bốn kêu liền,
| Phẩy không một, lại tới phiên một trăm.
| Vài điều xin cứ ước thầm,
| Vô cùng điều ước, ai cầm nổi đâu!
:::

| Cần gạt ở | Thùng đầu tiên phản đối | Vì sao |
|---|---:|---|
| $0{,}3$ | 4 | $0{,}3$ không nhỏ hơn $\frac14$ |
| $0{,}1$ | 10 | $0{,}1$ không nhỏ hơn $\frac1{10}$ |
| $0{,}01$ | 100 | $0{,}01$ không nhỏ hơn $\frac1{100}$ |
| $0{,}001$ | 1000 | $0{,}001$ không nhỏ hơn $\frac1{1000}$ |
| $0$ | không thùng nào | |

![Hình 7. Điều ước của Oliver cho mấy thùng đầu, với cần gạt ở 0,3. Thùng 1, 2 và 3 vừa ý. Thùng 4 thì không, và mọi thùng sau đó cũng không.](figs/07-vi.svg)

Đẩy cần khỏi số 0 ít đến đâu đi nữa thì cũng có một thùng ở tít cuối hàng phản đối. Những vị trí của cần làm Oliver vừa ý chỉ gồm một điểm 0, mà trên trục số, một điểm thì không phải là tập mở. Nếu đơn của Oliver là một tập mở thì cái cần gạt không liên tục. Nhưng thùng nào cũng theo cần rất êm, mà ta muốn giữ quy tắc vừa rồi: từng thùng êm là cả máy êm. Phải bỏ một bên, và bên phải bỏ là cái đơn.

Vì thế tập mở của một tích vô hạn cũng làm từ các dải như trước, ngoài ra không có gì khác. Mỗi dải mang một điều ước cho một thùng. Nhưng luật chỉ cho lấy phần chung của hữu hạn tập mở. Vì vậy một tập mở cơ sở chỉ đặt điều ước cho hữu hạn thùng, các thùng khác muốn mấy độ tùy ý. Nếu chỉ ước cho thùng 1, 2 và 3, cần gạt đứng đâu cũng được, miễn là lệch khỏi 0 chưa đến $\frac13$. Trong ba số dương luôn có một số nhỏ nhất, và số ấy vẫn dương. Còn vô số số dương, như $1$, $\frac12$, $\frac13$, cứ thế mãi, thì có thể xuống dần về 0, chẳng chừa lại chỗ nào. Với hữu hạn điều ước, quy tắc mỗi mắt một con vẫn đúng, vì hữu hạn tập mở của thời gian có phần chung là một tập mở.

Người ta cũng lập được danh sách cho phép mỗi thùng một điều ước, gọi là **tô pô hộp**. Với hai thế giới, hay với một nghìn, tô pô hộp chính là tô pô tích. Với vô số thế giới thì danh sách này có thể dài hơn, và ở đây dài đến nỗi cần gạt không còn liên tục. Khi nói "không gian tích", người làm toán hiểu là chỉ có hữu hạn điều ước.

## Con đường đã đi

![Hình 8. Từ hai kiểu ốc quế đến dãy thùng dài vô tận.](figs/08-vi.svg)

Lân cận của một cặp là chỗ hai dải gặp nhau, hoặc nhiều chỗ như thế gộp lại. Trên đường về, ông Möbius đi sau cùng, miệng hát khẽ bài mà thợ dệt quê ông vẫn hát bên khung cửi:

::: {.verse}
**Bài hát bên khung cửi**

| Một sợi dọc đi lên,
| Một sợi ngang đi tới.
| Chỗ nào hai sợi gặp
| Có một cặp đứng đợi.
|
| Hai dải vắt qua nhau
| Cho ta viên gạch nhỏ.
| Ao tròn cần muôn viên,
| Một viên, bờ còn ngỏ.
|
| Khung cửi rộng vô cùng,
| Sợi nhiều không đếm xuể.
| Lân cận buộc vài sợi,
| Bao sợi kia cứ để.
:::

Đến cổng vườn, ông dừng lại, rút trong túi ra một tấm bản đồ khác. Trên đó là một vương quốc hình chữ nhật. Sách hướng dẫn cho khách đi đường vỏn vẹn một câu: ai ra khỏi vương quốc ở phía đông thì ngay lúc ấy vào lại vương quốc ở phía tây. Alice lật tấm bản đồ, xem người khách vòng sang bên kia bằng lối nào. Mặt sau không có gì cả.

## Bí mật toán học

> **Tô pô tích của hai không gian:** các tập mở của $X\times Y$ là mọi hợp của các hình chữ nhật $U\times V$, với $U$ mở trong $X$ và $V$ mở trong $Y$.
>
> **Tô pô tích nói chung:** với các không gian $X_i$, một tập mở cơ sở của $\prod_i X_i$ là $\prod_i U_i$, trong đó mỗi $U_i$ mở trong $X_i$, và $U_i=X_i$ trừ một số hữu hạn chỉ số $i$. Đây là tô pô thô nhất làm cho mọi phép chiếu $p_i$ liên tục.
>
> **Ánh xạ đi vào một tích:** $f:Z\to\prod_i X_i$ liên tục khi và chỉ khi mỗi $p_i\circ f:Z\to X_i$ liên tục.
>
> **Các phép chiếu** là ánh xạ mở. Nói chung chúng không phải là ánh xạ đóng.
>
> **Bao đóng:** $\overline{\prod_i A_i}=\prod_i\overline{A_i}$.
>
> **Tô pô hộp:** mọi tích $\prod_i U_i$ của các tập mở đều là tập mở cơ sở. Khi chỉ có hữu hạn không gian, tô pô hộp là tô pô tích. Khi có vô số, tô pô hộp có thể có nhiều tập mở hơn, và quy tắc về ánh xạ có thể sai.

Cách đọc các ký hiệu: $\prod_i X_i$ là tích của tất cả các không gian $X_i$, mỗi điểm của tích có một tọa độ $x_i$ lấy từ mỗi không gian. Chỉ số $i$ có thể chạy qua $1;2$ hoặc qua một tập tên bất kỳ. Thô nhất nghĩa là có ít tập mở nhất. $p_i\circ f$ nghĩa là làm $f$ trước, chiếu sau, nên đó là tọa độ thứ $i$ của $f$. Ánh xạ mở đưa tập mở thành tập mở, ánh xạ đóng đưa tập đóng thành tập đóng. Dấu gạch trên $A$ chỉ bao đóng.

Viết theo ngôn ngữ này, cần gạt là $d(t)=(t;t;t;\dots)$. Với tô pô tích, $d$ liên tục, vì tọa độ nào cũng chỉ là $t$. Với tô pô hộp thì không: cái hộp $\prod_n(-\frac1n;\frac1n)$ là tập mở, mà chỉ có $t=0$ rơi vào đó. Cũng vì thế, khi $k$ lớn dần, các điểm $(\frac1k;\frac1k;\frac1k;\dots)$ tiến tới $(0;0;0;\dots)$ trong tô pô tích, còn trong tô pô hộp thì không. Điểm thứ $k$ bị thùng $k$ chặn lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Không gian tích | Vị kem và kiểu ốc quế | Gộp hai thế giới làm một |
| Phép chiếu | Cái bóng trên một cạnh | Lấy lại một tọa độ |
| Tô pô tích | Hai dải gặp nhau thành viên gạch | Biết lân cận của một cặp |
| Hợp của các viên gạch | Cái ao tròn | Nhớ rằng tập mở không nhất thiết là hình chữ nhật |
| Ánh xạ đi vào một tích | Mỗi mắt trông một con | Kiểm tra từng tọa độ một |
| Tích vô hạn | Chỉ ước cho vài thùng | Giữ cho cần gạt liên tục |

## Thử nghĩ xem

1. Một thế giới là một đoạn thẳng kể cả hai đầu mút, thế giới kia là một đường tròn. Tích của chúng trông như thế nào? Nếu cả hai đều là đường tròn thì sao?
2. Trong tích nhỏ ở Hình 5, tập mở nhỏ nhất chứa cặp $(b;b)$ là tập nào?
3. Một người khách muốn mọi thùng, không trừ thùng nào, lệch khỏi 0 chưa đến 1 độ. Cần gạt đứng ở đâu thì người ấy vừa ý? Đơn của người ấy có phải là tập mở của tô pô tích không?

::: {.answers}
**Lời giải.** 1. Tại mỗi điểm của đường tròn dựng lên một đoạn thẳng, nên tích là một cái ống có vành ở hai đầu, như cổ tay áo bằng giấy. Với hai đường tròn, tại mỗi điểm của đường tròn thứ nhất có một đường tròn khác, và tích là lớp vỏ của chiếc bánh vòng. Truyện sau sẽ làm cả hai bằng giấy. 2. Là cả thế giới. Tập mở duy nhất chứa $b$ trong thế giới nhỏ là $\{a;b\}$, nên hình chữ nhật nhỏ nhất quanh $(b;b)$ là toàn bộ tích. 3. Với mọi $t$ ở giữa $-1$ và $1$, không kể hai đầu. Cần gạt không phàn nàn gì, nhưng cái đơn không phải là tập mở: một tập mở cơ sở để gần hết các thùng được tự do, mà thùng tự do có thể ở 5 độ. Trong tô pô hộp thì đơn ấy mở.
:::

## Ghi chú lịch sử

**Những lân cận đáng ngờ.** Quy tắc chỉ cho hữu hạn điều ước là của Andrei Tikhonov ở Moskva. Đến năm 1926 ông đã tìm ra quy tắc này, trước khi tốt nghiệp đại học năm 1927. Nhà tô pô Pavel Aleksandrov về sau kể lại rằng ông đã đón định nghĩa ấy bằng vẻ ngờ vực. Ông thấy các lân cận này rộng quá, vì chúng chỉ khác cả không gian ở một số hữu hạn tọa độ. Một tô pô như thế thì nắm được gì về cái tích? Hóa ra định nghĩa ấy đúng, và nhờ nó Tikhonov chứng minh được một trong những định lý nổi tiếng nhất của tô pô: mọi tích của các không gian compact đều compact. Compact là gì thì một chương sau sẽ kể. Oliver cũng muốn lân cận hẹp hơn, nên cậu có nghi ngờ thì cũng là nghi ngờ cùng một bậc thầy.

*Nguồn: MacTutor History of Mathematics, "Andrei Nikolaevich Tikhonov".*
