---
title: Chiếc bàn dài
form: 2
quote: "Tôi giữ mọi thứ lại với nhau, thế mà chưa ai hỏi tôi đang giữ cái gì."
by: "Một chiếc kẹp giấy"
---

Bác phân thư ca đêm không bao giờ vứt giấy. Dưới gầm chiếc bàn dài có bốn thùng đầy những tờ khai cũ còn trắng một mặt, phong bì đã dùng, và cả những chiếc nhãn Oliver viết xong rồi lại rút gọn. Tàu đã đi, ấm nước đã đặt lên bếp, và tối ấy không còn thư nào nữa.

Giáo sư Abel ghé vào hỏi xem có thư cho mình không, rồi ngồi lại luôn. Alice đi lấy hộp bánh quy đựng kẹp giấy. Muốn lấy thì phải mời Euclid ra khỏi hộp trước đã. Trang này kể lại những việc họ đã làm quanh bàn cho đến nửa đêm, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: mười tám chiếc kẹp giấy

Bạn cần mười hai phong bì cũ và ba màu kẹp giấy, mỗi màu sáu chiếc. Kẹp xanh dương nghĩa là "ướt", kẹp cam nghĩa là "rách", kẹp tím nghĩa là "có dấu chân". Vậy cả sáu chiếc kẹp xanh dương hợp lại chính là danh sách những phong bì bị ướt. Một phong bì có thể mang vài chiếc kẹp, nhưng không được mang hai chiếc cùng màu.

Có hai luật:

1. Dùng hết mười tám chiếc kẹp. Như vậy mỗi danh sách có sáu phong bì.
2. Với hai màu bất kỳ, có đúng ba phong bì mang cả hai màu ấy. Phong bì mang đủ ba màu cũng được tính ở đây.

Bưu điện trung tâm cũng chỉ biết được chừng ấy: sáu cái ướt, sáu cái rách, sáu cái có dấu chân, và cứ hai danh sách thì chung nhau ba cái. *Có bao nhiêu phong bì bị hỏng, tức là mang ít nhất một chiếc kẹp?* Oliver bảo rằng cái này tính được, nên chỉ có một đáp số. Alice kẹp thử và ra một số. Đến lượt giáo sư kẹp, vẫn theo đúng hai luật ấy, lại ra một số khác.

Vậy phải hỏi cách khác. *Số phong bì hỏng nhỏ nhất là bao nhiêu, và lớn nhất là bao nhiêu?* Trước khi bắt đầu, bạn hãy đoán điều này: nếu có thêm phong bì mang đủ ba màu thì số phong bì hỏng sẽ ít đi hay nhiều lên?

::: {.play #paper-clips}
![Hình 1. Lúc đầu: sáu phong bì mang đủ ba màu. Danh sách nào cũng có sáu phong bì, nhưng cứ hai danh sách lại chung nhau sáu phong bì, chưa phải ba.](figs/01-vi.svg)

Làm trên giấy: mỗi lần chỉ dời một chiếc kẹp, và ghi một bảng nhỏ gồm sáu số, ba số cho ba danh sách, ba số cho ba cặp màu. Khi mỗi danh sách đều có 6 và mỗi cặp màu đều có 3, hãy đếm những phong bì có kẹp. Rồi tìm một cách khác. Phép tính ở mục 5.1 cho biết vì sao có nhiều cách: mọi số trong đó đều đã biết, trừ số cuối cùng.
:::

### Thí nghiệm thứ hai: những tấm thẻ trong bóng tối

Bạn cần năm cái cốc xếp thành hàng, đánh số từ $1$ đến $5$, và năm tấm thẻ mang các số ấy. Cốc là phong bì, thẻ là lá thư. Nhắm mắt xáo thẻ rồi bỏ vào mỗi cốc một tấm. Mở mắt ra, xem có mấy tấm đúng cốc. Gạch một nét vào bảng, rồi làm lại từ đầu.

Năm tấm thẻ có $5!=120$ cách nằm, khả năng như nhau. Vì vậy Alice đếm trước xem trong $120$ cách ấy, mỗi kết quả xuất hiện mấy lần. Muốn có $k$ tấm đúng, cô chọn $k$ tấm ấy rồi để những tấm còn lại sai hết, như ở mục 5.3. Hàng dưới là một buổi tối gồm $120$ lượt. Thẻ của buổi ấy do máy tính xáo, còn buổi tối của bạn sẽ ra những con số khác.

| Số thẻ đúng cốc | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Trong 120 cách | 44 | 45 | 20 | 10 | 0 | 1 |
| Một buổi tối, 120 lượt | 46 | 43 | 21 | 10 | 0 | 0 |

![Hình 2. Năm tấm thẻ, 120 lượt. Khung và số màu cam là số đếm trên tất cả các cách, cột và số màu xanh là buổi tối ấy.](figs/02-vi.svg)

Cách duy nhất mà cả năm tấm đều đúng đã không xuất hiện, chuyện ấy cũng thường thôi. Một phần $120$ không có nghĩa là cứ $120$ lượt lại gặp một lần. Nhưng số $0$ dưới cột bốn thì thuộc loại khác. Bạn có chơi một trăm năm cũng không gạch được nét nào vào đó. Bạn còn nhớ vì sao không?

Rồi bác phân thư đưa ra một vụ cá cược. *Không tấm nào đúng cốc thì cháu thắng. Cháu được tự chọn số thẻ, từ một đến mười. Cháu lấy mấy tấm?* Oliver lấy mười, vì càng nhiều thẻ thì càng nhiều chỗ để sai. Bạn hãy tự chọn trước đã.

::: {.play #dark-cups}
![Hình 3. Một lượt với năm tấm thẻ. Tấm thứ ba đúng cốc, nên lượt này thua.](figs/03-vi.svg)

Làm trên giấy: với một, hai và ba tấm thẻ, hãy viết ra tất cả các cách rồi đếm những cách không có tấm nào đúng. Với nhiều thẻ hơn, hãy dùng tổng ở mục 5.3, $1-1+\frac12-\frac16+\frac1{24}-\cdots$, tính đến phần ứng với số thẻ của bạn. Để ý xem phần nào bớt đi, phần nào trả lại.
:::

### Thí nghiệm thứ ba: cái sàng trên giấy kẻ ô

Bạn cần giấy kẻ ô và một cây bút chì đậm. Vẽ bốn hàng, mỗi hàng ba mươi ô. Đó là các số từ $1$ đến $120$, viết hết hàng này sang hàng khác, nên hàng thứ hai bắt đầu bằng $31$. Bây giờ hãy tô đen mọi bội của $2$, rồi mọi bội của $3$, rồi mọi bội của $5$. Ô nào đã đen thì cứ để đen.

Đoán trước đã: trong $120$ ô, còn bao nhiêu ô trắng? Và chúng có nằm lung tung không?

Còn $32$ ô, mỗi hàng tám ô, thẳng cột với nhau như những khung cửa sổ. Lý do là $30$ chia hết cho cả $2$, $3$ và $5$. Cộng $30$ vào một số thì số ấy giữ nguyên những ước này, không mất ước nào và cũng không thêm ước nào trong số đó. Tám cột trắng là những số từ $1$ đến $30$ nguyên tố cùng nhau với $30$, vậy $\varphi(30)=8$. Giờ hãy soi tờ giấy vào gương. Nếu bỏ ô cuối cùng, hàng thứ nhất nhìn từ phải sang cũng giống hệt nhìn từ trái sang. Đó là vì nếu $k$ và $30$ có một ước chung lớn hơn $1$ thì $30-k$ cũng chia hết cho ước ấy.

![Hình 4. Trên: các ô trắng sau khi tô bội của 2, 3 và 5. Dưới: các bội của 7 cũng bị gạch, màu cam.](figs/04-vi.svg)

Đến lượt số $7$. Số này không khớp với hàng ba mươi ô, và rơi trúng năm ô trắng ở năm cột khác nhau: $7$, $49$, $77$, $91$ và $119$. Còn lại $27$ ô. Phép tính ở mục 5.2 cho cùng kết quả mà chẳng cần đến bút chì:

| Bội của | Có bao nhiêu, tính đến 120 | Cộng lại |
|---|---|---:|
| một trong các số 2, 3, 5, 7 | $60+40+24+17$ | 141 |
| hai số trong đó | $20+12+8+8+5+3$ | 56 |
| ba số trong đó | $4+2+1+1$ | 8 |
| cả bốn số | $210$ đã quá lớn | 0 |

$$120-141+56-8+0=27$$

Vậy $27$ số ấy là những số nào? Một trong số đó là số $1$. Các số còn lại đều là **số nguyên tố**, chỉ chia hết cho $1$ và cho chính mình. Thật vậy, giả sử một số trong đó là tích của hai số nhỏ hơn. Cả hai số ấy đều lớn hơn $1$, và không số nào là bội của $2$, $3$, $5$ hay $7$. Nhưng các số từ $2$ đến $10$ đều là bội của một trong bốn số này. Vậy cả hai đều từ $11$ trở lên, và tích của chúng ít nhất là $121$. Tờ giấy dừng lại ngay trước đó một ô.

Thế là có $26$ số nguyên tố trên các ô trắng, còn chính $2$, $3$, $5$ và $7$ thì đã bị tô đen. Tổng cộng có $30$ số nguyên tố không vượt quá $120$. Phép tính cho biết có bao nhiêu số. Đó là những số nào thì phải nhìn tờ giấy mới thấy.

## Câu đố

1. Một trường có ba mươi học sinh. $18$ em có xe đạp, $15$ em nuôi mèo, $10$ em có cả hai. Bao nhiêu em không có xe đạp mà cũng không nuôi mèo? Bao nhiêu em có đúng một trong hai thứ?
2. Một bản báo cáo viết: "Trong $100$ lá thư có $70$ lá ướt, $60$ lá rách, và $20$ lá vừa ướt vừa rách." Bưu điện trung tâm trả lại ngay, chẳng cần xem lá thư nào. Vì sao? Ít nhất phải có bao nhiêu lá vừa ướt vừa rách?
3. Từ $1$ đến $1000$ có bao nhiêu số không chia hết cho $4$ mà cũng không chia hết cho $6$? Oliver tính ra $625$. Cậu sai ở chỗ nào?
4. Sáu lá thư được bỏ vào sáu phong bì của chúng trong bóng tối. Điều nào dễ xảy ra hơn: không lá nào đúng, hay chỉ một lá đúng?
5. Bốn lá thư đánh số từ $1$ đến $4$ được xếp thành một hàng. Bác phân thư cứ bồn chồn mỗi khi thấy một lá đứng ngay sau lá mang số liền trước, như trong hàng $3$, $1$, $2$, $4$, ở đó $2$ đứng ngay sau $1$. Có bao nhiêu cách xếp để bác được yên lòng? (Có ba lỗi có thể xảy ra. Nếu gặp lỗi "$2$ ngay sau $1$", hãy dán hai lá ấy làm một.)
6. Một vòng quay có ba phần bằng nhau: xanh dương, cam và xanh lá. Bạn quay bốn lần. Xác suất để thấy đủ ba màu là bao nhiêu?
7. Oliver viết nhãn "lá thứ $k$ trong số $n$ lá" cho $n$ lá thư, và đúng một nửa số nhãn không rút gọn được. $n$ có thể là những số nào?
8. Với một bao thư, các danh sách một lỗi cộng lại được $S_1=90$, các danh sách hai lỗi được $S_2=14$, các danh sách ba lỗi được $S_3=3$. Đến đó thì đèn tắt. Phong bì mới đóng thành gói mười cái. Bạn đặt mấy gói?
9. (Khó.) Sau trận bão ở mục 5.2, các danh sách cộng lại được $S_1=276$, $S_2=184$, $S_3=60$, $S_4=8$. Alice bảo rằng $S_1-2S_2+3S_3-4S_4$ là số lá thư mắc **đúng một** lỗi. Hãy tính số ấy và tìm xem vì sao cô đúng. Tổng này đếm một lá mắc hai lỗi mấy lần? Ba lỗi? Bốn lỗi?

::: {.answers}
**Lời giải.**

1. Có $18+15-10=23$ em có ít nhất một trong hai thứ, vậy $7$ em không có thứ nào. $8$ em chỉ có xe đạp, $5$ em chỉ nuôi mèo, vậy $13$ em có đúng một thứ.
2. Nếu thế thì $70+60-20=110$ lá bị hỏng, mà chỉ có $100$ lá. Ít nhất $70+60-100=30$ lá phải vừa ướt vừa rách.
3. $1000-250-166+83=667$. Chia hết cho cả $4$ và $6$ nghĩa là chia hết cho $12$, và có $83$ bội của $12$. Oliver lấy $24=4\cdot6$ nên chỉ trả lại $41$.
4. Không lá nào đúng: $D_6=265$ trong $720$ cách. Chỉ một lá đúng: chọn lá ấy có $6$ cách, năm lá kia sai hết có $44$ cách, tổng cộng $264$. Vậy "không lá nào" nhỉnh hơn, đúng một cách.
5. $11$. Có $24$ cách xếp. Với một lỗi, ta dán hai lá làm một, ba mảnh có $3!=6$ thứ tự, nên ba lỗi bớt đi $18$. Với hai lỗi thì còn hai mảnh, có $2$ thứ tự, mà có $3$ cặp lỗi, nên trả lại $6$. Với cả ba lỗi chỉ có một cách xếp. $24-18+6-1=11$.
6. Có $3^4=81$ cách. Số cách có đủ ba màu là $81-3\cdot16+3\cdot1=36$. Xác suất là $\frac{36}{81}=\frac49$.
7. Các lũy thừa của hai: $2$, $4$, $8$ và cứ thế. Một nửa của $n$ là số nguyên nên $n$ chẵn, và riêng số $2$ đã lấy đi một nửa. Nếu $n$ còn ước nguyên tố nào khác thì ước ấy sẽ lấy thêm từ phần còn lại. Vậy không có số nào khác.
8. Tám gói. Nhiều nhất $90-14+3=79$ lá bị hỏng, ít nhất $90-14=76$ lá. Với số nào trong khoảng ấy cũng cần tám gói.
9. $276-368+180-32=56$, đúng như bảng ở mục 5.2. Lá mắc một lỗi được đếm một lần. Hai lỗi: $2-2\cdot1=0$. Ba lỗi: $3-2\cdot3+3\cdot1=0$. Bốn lỗi: $4-2\cdot6+3\cdot4-4\cdot1=0$. Lá không có lỗi thì không nằm trong danh sách nào.

*Mười tám chiếc kẹp.* Nhỏ nhất là $9$, lớn nhất là $12$. Nếu có $k$ phong bì mang đủ ba màu thì có $18-9+k=9+k$ phong bì hỏng, và $k$ có thể là $0$, $1$, $2$ hoặc $3$. Với $k=0$: ba cái xanh dương và cam, ba cái xanh dương và tím, ba cái cam và tím. Với $k=3$: ba phong bì mang đủ ba màu, còn chín phong bì mỗi cái một chiếc kẹp. Vậy càng có nhiều phong bì đủ ba màu thì **càng nhiều** phong bì hỏng. Các cặp màu hết sớm hơn, nên những chiếc kẹp còn lại phải nằm riêng.

*Vụ cá cược.* Hai tấm. Khi đó trung bình hai lượt bạn thắng một. Với một tấm thì không bao giờ thắng, với ba tấm thì xác suất thắng là một phần ba. Tốt nhì là bốn tấm, với $0{,}375$. Với năm tấm, xác suất vào khoảng $0{,}367$, còn với sáu hay mười tấm thì khoảng $0{,}368$. Hãy nhìn tổng: sau $1-1=0$, ta được trả lại $\frac12$, và với hai tấm thì tổng dừng ở đó. Nhiều thẻ hơn thì tiếp theo bị bớt $\frac16$, và những phần sau nữa không bao giờ bù lại hết. Còn vì sao cột bốn không bao giờ có nét gạch? Nếu bốn tấm đã đúng thì chỉ còn một cái cốc cho tấm thứ năm, và đó là cốc của chính tấm ấy.
:::

## Sổ tay của cả chương

Mười một giờ đêm, trà đã nguội. Alice chép cả chương vào mặt trắng của một tờ khai cũ, tờ "Thất lạc bao thư, phần B".

| Truyện | Câu hỏi | Cái gì được coi là lỗi | Viết ra điều gì | Cẩn thận |
|---|---|---|---|---|
| Ướt hay rách | Bao nhiêu lá có tên trong danh sách? | Ướt, rách, dấu chân | $\lvert A\rvert+\lvert B\rvert-\lvert A\cap B\rvert$ | Tìm xem "cả hai" nghĩa là gì |
| Bớt đi, trả lại | Bao nhiêu lá không có lỗi? | Bao nhiêu loại lỗi cũng được | $N-S_1+S_2-S_3+\cdots$ | "Ít nhất các lỗi này", không phải "chỉ các lỗi này" |
| Không lá nào đúng | Khả năng tất cả đều sai là bao nhiêu? | Một lá thư đúng chỗ | $D_n=n!\left(1-1+\frac12-\cdots\right)$ | Gần $\frac1e$, nhưng không bao giờ tới |
| Không ai về tay không | Bao nhiêu cách không bỏ sót ai? | Một khay không có thư | $3^7-3\cdot2^7+3$ | Chia mỗi người một lá trước là đếm trùng |
| Chẳng có gì chung | Bao nhiêu nhãn phải viết đủ? | Một số nguyên tố là ước của cả hai | $n\left(1-\frac1p\right)\left(1-\frac1q\right)\cdots$ | Chỉ lấy ước nguyên tố, mỗi ước một lần |
| Chuyến tàu | Phép tính dở dang đáng giá bao nhiêu? | Lỗi nào cũng được | $S_1-S_2\le D\le S_1$ | Tính thêm chưa chắc đã gần hơn |

Ở hàng cuối, $D$ là số lá thư bị hỏng. Dưới bảng, Alice ghi điểm chung của cả sáu truyện. Ta đếm xem bao nhiêu thứ có ít nhất những lỗi đã chọn, vì việc ấy chỉ cần nhìn vào các danh sách. Rồi các dấu cộng trừ luân phiên cho ta số những thứ không có lỗi nào.

::: {.verse}
**Chiếc bàn dài**

| Ấm trà đã nguội từ lâu,
| Mèo nằm trong hộp, gối đầu ngủ say.
| Cộng bao danh sách vào đây,
| Tên nào trùng cặp, bớt ngay một phần.
| Bộ ba trả lại cho cân,
| Mỗi tên rốt cuộc một lần mà thôi.
| Đếm thư lành khó, bạn ơi,
| Đếm ngay chỗ hỏng, xong rồi trừ ra.
:::

Đến nửa đêm, bác phân thư mới nhớ ra là có thư cho giáo sư thật. Trên giá có lá thư thứ tám không địa chỉ, mà chẳng ai khác hỏi xin. Giáo sư đọc ngay dưới ngọn đèn. Thư dài bốn trang, chỉ bàn về các thư viện, và ông bảo hiếm khi ông thấy mình đồng ý với ai đến thế. Rồi ông về nhà viết thư trả lời.

## Cánh cửa tiếp theo

Sáng hôm sau, con đường trước cửa phòng phân thư biến mất. Trận bão làm long hết đá lát, nên Đội lát đường đã cạy cả lên, và một bác thợ đang đứng trên cát. Bên cạnh bác có hai đống đá, một đống viên ngắn, một đống viên dài. Một viên dài bằng đúng hai viên ngắn.

Từ mép đường đến cửa vừa đủ chỗ cho mười viên ngắn. Tất nhiên cũng có thể lát năm viên dài, hoặc xen lẫn hai loại. Oliver hỏi có bao nhiêu cách lát. Bác thợ không ngồi đếm. Bác bảo muốn biết thì trước hết phải biết số cách lát chín viên và tám viên đã.

![Hình 5. Lối đi đến cửa và hai đống đá.](figs/05-vi.svg)

Alice nhớ lại cái đêm tắt đèn. Số của mười lá thư đã suy ra từ số của chín lá. Có phải lúc nào cũng leo được như thế, từ số nhỏ lên số lớn? Và nếu được, có phải đặt chân lên từng bậc một không?
