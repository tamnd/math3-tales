---
title: Xưởng thực hành của những chiếc cân
form: 2
---

Giáo sư Abel đặt năm chiếc túi giấy lên bàn phòng thí nghiệm rồi đi mất. Ông coi đó cũng là một cách dạy học.

Bên cạnh mấy chiếc túi có một tờ hóa đơn bánh, tấm bản đồ của một thị trấn không có thật, và một hộp thiếc đựng đậu. Oliver mở hộp ra xem, thất vọng, đậy lại. Ở đây có ba thí nghiệm. Thí nghiệm đầu chỉ cần một ngón tay, thí nghiệm thứ hai cần hộp đậu, thí nghiệm thứ ba cần một người biết giữ bí mật. Sau đó là mười câu đố.

## Phòng thí nghiệm

### Có bao nhiêu bảng giá?

Bà bán bánh ở truyện 2.4 thì bạn quen rồi, bà không bao giờ nói giá. Một bánh táo và một bánh lê cộng lại là $10$ đồng. Đó là hóa đơn thứ nhất, và nó giữ nguyên. Hóa đơn thứ hai thì bạn được chọn. Những giá nào khớp với cả hai tờ?

::: {.play #cake-receipts}
![Hình 1. Mỗi hóa đơn là một đường thẳng. Điểm tròn là một bảng giá: bánh táo 7 đồng, bánh lê 3 đồng. Điểm ấy nằm trên cả hai đường nên khớp với cả hai hóa đơn.](figs/01-vi.svg)

**Hóa đơn của bà bán bánh.** Hãy chọn hóa đơn thứ hai. Đoán trước xem có bao nhiêu bảng giá khớp với cả hai tờ: không có, một, hay vô số. Sau đó cho điểm tròn chạy dọc đường màu xanh và gom những bảng giá khớp. Chơi trên giấy thì vẽ đường $x+y=10$ trên giấy ô vuông, $x$ là giá bánh táo, $y$ là giá bánh lê. Một người vẽ thêm đường thứ hai. Người kia nói có bao nhiêu điểm nằm trên cả hai đường, và nếu có thì chỉ ra một điểm.
:::

Điểm tròn có thể đi xuống dưới số không. Ở đó có loại bánh mang giá âm, tức là ai lấy bánh thì được bà trả thêm tiền. Các phương trình không phản đối chuyện này. Chỉ có bà bán bánh phản đối.

### Năm túi đậu

Bạn cần năm chiếc túi giấy, một cây bút chì, một ít đậu khô và một người chơi cùng. Ghi chữ $D$ (đỏ) lên hai túi, chữ $X$ (xanh) lên hai túi, chữ $T$ (trắng) lên một túi. Bạn quay ra nhìn cửa sổ, người kia bỏ đậu vào túi. Hai túi cùng chữ thì phải có số hạt bằng nhau.

Bây giờ bạn được hỏi ba tổng, chẳng hạn "Hai túi đỏ với túi trắng có tất cả bao nhiêu hạt?" Mỗi câu hỏi phải gồm ít nhất hai túi, để không ai hỏi thẳng một túi có mấy hạt. Alice đã hỏi ba câu sau.

| Các túi trong câu hỏi | Tổng | Số hạt |
|---|---|---:|
| Một đỏ, một xanh, một trắng | $x+y+z$ | $12$ |
| Hai đỏ, một xanh, một trắng | $2x+y+z$ | $16$ |
| Một đỏ, hai xanh, một trắng | $x+2y+z$ | $17$ |

![Hình 2. Ba câu hỏi. Câu thứ hai hơn câu thứ nhất một túi đỏ, câu thứ ba hơn câu thứ nhất một túi xanh.](figs/02-vi.svg)

Câu thứ hai chính là câu thứ nhất thêm một túi đỏ. Vậy túi đỏ có $16-12=4$ hạt. Cũng thế, túi xanh có $17-12=5$ hạt. Còn lại cho túi trắng $12-4-5=3$ hạt. Alice chọn câu hỏi khéo đến mức chưa khử thì đã gần khử xong.

Đến lượt Oliver, vẫn mấy chiếc túi ấy. Cậu hỏi một đỏ và một xanh, được $9$. Cậu hỏi một xanh và một trắng, được $8$. Rồi cậu hỏi một đỏ, hai xanh và một trắng, được $17$. Câu này không hỏi cũng biết, vì nó chỉ là hai câu trước gộp lại. Chưa ai đếm hạt đậu nào mà đã có sẵn một hàng toàn số không. Nếu túi xanh có $t$ hạt thì túi đỏ có $9-t$ hạt và túi trắng có $8-t$ hạt. Số nguyên $t$ nào từ $0$ đến $8$ cũng khớp, nên trước mặt Oliver vẫn còn chín khả năng.

Hãy chơi vài lượt, rồi thử tìm ba câu hỏi vô ích như của cậu. Sau đó thử một trò khác: bỏ dư một hạt vào một trong hai túi đỏ, và xem các tổng cho biết điều gì. Có khi chúng không thể cùng đúng, hoặc tính ra một túi có nửa hạt hay ít hơn không hạt. Khi ấy ta biết là có chỗ sai. Cũng có khi mọi số vẫn nguyên vẹn, và chẳng ai nhận ra.

### Thị trấn trên giấy

Vẽ tấm bản đồ này lên một tờ giấy lớn. Thị trấn có năm quảng trường và sáu con phố có mũi tên. Hai mươi hạt đậu đi vào ở $A$, hai mươi hạt đi ra ở $E$. Không hạt nào ở lại quảng trường.

![Hình 3. Thị trấn có sáu con phố. Mỗi chữ cái là số hạt đậu đi qua con phố ấy.](figs/03-vi.svg)

Người chơi thứ hai nghĩ ra sáu con số cho sáu con phố, sao cho quảng trường nào cũng khớp, đặt đậu lên từng phố rồi lấy băng giấy che lại. Bạn muốn biết cả sáu con số. Phải lật mấy băng giấy?

Có sáu ẩn, và mỗi quảng trường cho một phương trình:

| Quảng trường | Số hạt đi vào | Số hạt đi ra |
|---|---:|---:|
| $A$ | $20$ | $a+b$ |
| $B$ | $a$ | $c+d$ |
| $C$ | $b+c$ | $e$ |
| $D$ | $d$ | $f$ |
| $E$ | $e+f$ | $20$ |

Giống như ở thành phố ống nước, một trong năm phương trình suy ra được từ bốn phương trình kia. Vậy hạng là $4$, và có $6-4=2$ ẩn tự do. Lật một băng thì không bao giờ đủ, lật hai băng thì có thể đủ.

Nhưng không phải hai băng nào cũng được. Giả sử dưới băng đầu tiên là $a=12$. Nếu lật tiếp $b$, bạn thấy $8$, mà điều ấy đã biết rồi, vì $a+b=20$. Nếu lật $c$, bạn thấy $5$. Khi ấy $d=12-5=7$, $e=8+5=13$, $f=7$, và thị trấn không còn gì để giấu.

Có bốn cặp phố không nên chọn: $a$ và $b$, $e$ và $f$, $d$ và $f$, $d$ và $e$. Ở cặp nào cũng vậy, hai con phố ấy là lối đi duy nhất giữa một phần của thị trấn và phần còn lại. Với $d$ và $e$, một bên là $A$, $B$, $C$, bên kia là $D$, $E$. Cả hai mươi hạt đều phải đi sang, nên $d+e=20$, và lật băng thứ nhất rồi thì băng thứ hai không cho biết thêm gì. Với $d$ và $f$, quảng trường $D$ đứng riêng một bên. Bao nhiêu hạt vào đó thì bấy nhiêu hạt ra, nên $d=f$.

## Câu đố

1. Vừa gà vừa chó, bó lại cho tròn, ba mươi sáu con, một trăm chân chẵn. Hỏi có bao nhiêu con gà?
2. Hai số có tổng bằng $15$ và hiệu bằng $3$. Đó là hai số nào?
3. Một quyển sách và hai cây bút giá $12$ đồng. Hai quyển sách và hai cây bút giá $20$ đồng. Mỗi thứ giá bao nhiêu?
4. Mỗi hệ sau có bao nhiêu nghiệm? Hệ thứ nhất: $x+y=7$ và $3x+3y=21$. Hệ thứ hai: $x+y=4$ và $x+y=6$. Hệ thứ ba: $x+y=4$ và $x-y=6$.
5. Bạn chỉ được đi hai kiểu bước, kiểu $(1;2)$ và kiểu $(3;1)$. Làm sao đi từ $(0;0)$ đến $(9;8)$?
6. Trong hệ $x+2y=3$, $2x+cy=7$, có người làm đổ mực lên số $c$. Với $c$ nào thì hệ vô nghiệm? Nếu $c=5$ thì sao?
7. Một hệ phương trình tuyến tính có hai nghiệm $(1;3)$ và $(3;7)$. Bạn chỉ được biết có thế. Hãy tìm thêm ba nghiệm nữa.
8. Bếp ga du lịch đốt propan. Một phân tử propan có $3$ nguyên tử cacbon và $8$ nguyên tử hydro. Gặp các cặp oxy, nó cháy thành khí cacbonic, gồm $1$ cacbon và $2$ oxy, và nước, gồm $2$ hydro và $1$ oxy. Một phân tử propan cần bao nhiêu cặp oxy?
9. Một cái máy giải một hệ lớn không có số không nào. Nếu số ẩn gấp ba thì thời gian gấp khoảng mấy lần?
10. Oliver bảo cậu vừa tìm được một hệ phương trình tuyến tính có hai phương trình, ba ẩn và đúng một nghiệm. Vì sao cậu nhầm?

::: {.answers}
**Lời giải.** 1. Gọi $x$ là số gà, $y$ là số chó. Ta có $x+y=36$ và $2x+4y=100$. Lấy phương trình thứ hai trừ hai lần phương trình thứ nhất thì còn $2y=28$. Vậy có $14$ con chó và $22$ con gà. Cũng có thể bảo mọi con chó đứng lên bằng hai chân. Khi ấy dưới đất có $72$ chân, còn thiếu $28$ chân là của $14$ con chó.

2. Từ $x+y=15$ và $x-y=3$, cộng lại ta được $2x=18$. Hai số là $9$ và $6$.

3. Lần mua thứ hai hơn lần thứ nhất một quyển sách và đắt hơn $8$ đồng. Vậy quyển sách giá $8$ đồng, cây bút giá $2$ đồng.

4. Hệ thứ nhất có vô số nghiệm, vì phương trình sau gấp ba lần phương trình trước. Hệ thứ hai vô nghiệm, vì một tổng không thể vừa bằng $4$ vừa bằng $6$. Hệ thứ ba có đúng một nghiệm: $x=5$, $y=-1$.

5. Đi $x$ bước kiểu thứ nhất và $y$ bước kiểu thứ hai thì cần $x+3y=9$ và $2x+y=8$. Suy ra $x=3$ và $y=2$. Đây là bức tranh theo cột ở truyện 2.1.

6. Lấy phương trình thứ hai trừ hai lần phương trình thứ nhất thì còn $(c-4)y=1$. Với $c=4$, ta được $0=1$, nên hệ vô nghiệm. Với $c=5$, ta được $y=1$, rồi $x=1$.

7. Nếu hai điểm cùng thỏa mãn mọi phương trình thì cả đường thẳng qua hai điểm ấy cũng thỏa mãn. Từ điểm thứ nhất đến điểm thứ hai là một bước $(2;4)$. Vậy $(5;11)$, $(-1;-1)$ và điểm chính giữa $(2;5)$ cũng là nghiệm.

8. Giả sử $a$ phân tử propan và $b$ cặp oxy cháy thành $c$ phân tử khí cacbonic và $d$ phân tử nước. Đếm cacbon: $3a=c$. Đếm hydro: $8a=2d$. Đếm oxy: $2b=2c+d$. Với $a=1$ ta được $c=3$, $d=4$ và $b=5$. Vậy cần năm cặp oxy.

9. Khoảng $3\cdot3\cdot3=27$ lần.

10. Hai phương trình thì có nhiều nhất hai phần tử trụ. Vậy nếu hệ có nghiệm thì trong ba ẩn phải có ít nhất một ẩn không có phần tử trụ, tức là ẩn tự do, và khi ấy có vô số nghiệm. Hệ hai phương trình ba ẩn hoặc vô nghiệm, hoặc có vô số nghiệm, không bao giờ có đúng một nghiệm.
:::

## Sổ tay của cả chương

| Ý tưởng | Hình ảnh để nhớ | Trả lời câu hỏi nào |
|---|---|---|
| Bức tranh theo hàng | Hai đường phấn cắt nhau | Số nào khớp mọi phương trình cùng một lúc? |
| Bức tranh theo cột | Mỗi mũi tên đi mấy bước thì tới đích | Mỗi thứ cần bao nhiêu? |
| Phép khử | Lấy đi hàng như nhau ở hai đĩa cân | Làm sao bỏ bớt từng ẩn một? |
| Phép biến đổi hàng | Bước nào cũng đi ngược lại được | Đáp số có còn là đáp số cũ không? |
| Hạng | Tờ ghi chép thứ tư chỉ nhắc lại chuyện cũ | Bao nhiêu phương trình nói điều mới? |
| Ẩn tự do | Điểm tròn trượt dọc đường thẳng | Viết ra mọi đáp số bằng cách nào? |
| Hệ thuần nhất | Bóng bay và bao hàng giữ nhau lơ lửng | Các đáp số trượt theo hướng nào? |
| Mạng lưới | Nước chạy vòng quanh mãi | Phải đo những ống nào? |
| Chi phí | Tòa tháp gồm những lớp gạch vuông | Mất bao lâu thì tính xong? |
| Chọn phần tử trụ, điều kiện xấu | Lá thư cân chung với con ngựa, và hai nét chì gần trùng nhau | Đáp số có tin được không? |

::: {.verse}
**Chúc cân ngủ ngon**

| Hai bên cùng bớt đi
| Những phần nặng bằng nhau,
| Đòn cân nằm yên đó,
| Chẳng biết nghiêng về đâu.
|
| Còn một bao một bên,
| Thế là xong, biết cả.
| Còn không với lại không,
| Dễ có ẩn thong thả.
|
| Bên này không còn gì,
| Bên kia ghi số bảy?
| Có người chép nhầm rồi,
| Mai xem lại tờ giấy.
:::

## Cánh cửa tiếp theo

Ông Edmund đã nhận lại các quả cân, và bây giờ ông chỉ cân theo một kiểu: lần đầu một bao trà với một bao quế, lần sau hai bao trà với một bao quế. Nhưng mỗi chuyến hàng, bao trà lại nặng một khác. Thế là tàu nào cập bến cũng đem đến cho ông một cặp số mới, và ông lại ngồi tính hai tổng ấy từ đầu.

Giáo sư nhìn cảnh ấy suốt một tuần. Rồi ông lấy trong tủ ra một chiếc hộp gỗ nhỏ có bốn núm xoay, và vặn chúng về $1$, $1$, $2$, $1$, đúng bằng số bao trên cân. Alice viết $(6;4)$ lên một mảnh giấy rồi đút vào một bên hộp. Bên kia chạy ra $(10;16)$. Chiếc hộp làm đúng việc của ông Edmund, chỉ là không thở dài.

Oliver thì đút vào một tờ giấy có vẽ hình vuông, để xem có chuyện gì xảy ra. Hình chạy ra bị nghiêng đi, thành một hình bình hành. Cậu vặn núm cuối từ $1$ sang $2$ rồi đút hình vuông vào lần nữa. Lần này trên giấy chỉ có một đoạn thẳng mảnh, cả hình vuông đã xẹp vào trong đó.

![Hình 4. Chiếc hộp có bốn núm xoay. Hộp thứ nhất biến hình vuông thành hình bình hành. Hộp thứ hai chỉ khác ở núm cuối, và hình vuông thành một đoạn thẳng.](figs/04-vi.svg)

Một với một, hai với hai: Alice nhận ra những con số trong hai tờ hóa đơn nói cùng một chuyện. Vậy là bốn con số của một hệ phương trình có thể làm biến đổi cả một tờ giấy cùng lúc, chứ không chỉ một cặp số. Chiếc hộp ấy còn làm được gì nữa, và có vặn cho nó chạy ngược lại được không?
