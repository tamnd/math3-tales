---
title: Có một và chỉ một
form: 2
quote: "Đánh rơi: chiếc chìa duy nhất của cửa số 7. Ai nhặt được xin trả lại cả hai."
by: "Tờ giấy dán ở cửa kính của tiệm, hôm thứ Sáu"
---

Ông khách nhà số $7$ đến ăn sáng ở tiệm, tay cắp theo một cái ghế. Cả đêm qua cái ghế ấy chèn dưới tay nắm cửa nhà ông, và ông không nỡ để nó ở nhà một mình. Ông đặt lên quầy chiếc chìa của mình, răng $3$-$1$-$4$, rồi đặt cạnh nó tờ giấy hứa tối hôm trước. *Cửa số 7 có một chiếc chìa*, bà Kennax đã viết như vậy, và còn nghĩ mình viết thế là chu đáo.

Ông bảo ông đã nằm trên giường đọc nó mười một lần. Nó đúng, mà chẳng giúp được gì. Bởi giả sử có hai chiếc, hay chín chiếc, thì tờ giấy vẫn đúng. "Có một" chỉ nghĩa là tìm được ít nhất một. Tờ giấy đâu có bảo thôi khỏi tìm nữa.

Bà Kennax bèn lấy tờ giấy mới và viết *có một chiếc và chỉ một chiếc*. Giờ thì bà phải cho người ta thấy điều đó. Biết đặt cái gì lên quầy để chỉ ra một chiếc chìa không hề có?

## Không có, có một, hay có nhiều

Ngày thường, ta hiểu hai chữ "có một" theo nghĩa khác. Ai bảo trong bếp có một cái ghế thì ta chờ thấy một cái, không phải năm. Trong toán học, có năm cái ghế thì câu "có một cái ghế" vẫn đúng. Vì thế muốn nói "chỉ một" ta phải thêm một câu nữa.

Trước hết Alice xem ổ khóa làm được những gì. Chìa có ba răng, mỗi răng cao từ $1$ đến $4$. Vậy có $4\cdot4\cdot4=64$ kiểu răng. Ở đây hai chiếc chìa có cùng kiểu răng được coi là cùng một chiếc chìa, dù một chiếc có buộc nơ đỏ. Bao nhiêu kiểu mở được một cánh cửa? Răng nào ổ khóa không kiểm tra thì răng ấy có bốn độ cao để chọn.

| Cửa | Ổ khóa đòi | Số kiểu răng mở được |
|---|---|---:|
| Cửa vẽ | không có ổ khóa | $0$ |
| 7 | ba răng $3$, $1$, $4$ | $1$ |
| 12 | răng thứ hai $3$, răng thứ ba $1$ | $4$ |
| 9 | răng thứ hai $3$ | $4\cdot4=16$ |
| Kho than | không đòi gì, khóa mòn rồi | $4\cdot4\cdot4=64$ |

![Hình 1. Ba cánh cửa cùng mọi kiểu răng mở được chúng. Không có chiếc nào, có một và chỉ một, có nhiều hơn một.](figs/01-vi.svg)

"Có một và chỉ một" gồm hai lời hứa. **Có ít nhất một**: đó là chữ "có" ta đã quen. Và **có nhiều nhất một**: ai tìm được hai thì thật ra đã gặp cùng một chiếc hai lần. Kho than giữ lời thứ nhất và làm hỏng lời thứ hai. Còn cửa vẽ thì sao? Chẳng chiếc chìa nào mở được nó, nên cũng chẳng có hai chiếc. Nó giữ lời thứ hai và làm hỏng lời thứ nhất. Từ lời này không suy ra được lời kia.

## Oliver thử cho bằng hết

Lời thứ nhất xong ngay. Bà Kennax cắm chiếc $3$-$1$-$4$ vào ổ khóa cửa số $7$, và nó xoay.

Với lời thứ hai, Oliver đã có kế hoạch. Cậu lục hết chìa còn lại trong tiệm, mỗi kiểu răng giữ một chiếc, được $20$ chiếc, xếp vào hộp bánh rồi bê sang cửa số $7$. Cậu thử lần lượt từng chiếc. Không chiếc nào xoay. Đến mười giờ cậu đã viết xong chứng minh ở mặt sau tờ giấy hứa.

1. *Chìa 3-1-4 mở được cửa số 7.*
2. *Tôi đã thử 20 kiểu răng khác có trong tiệm. Không kiểu nào mở được.*
3. *Vậy không chiếc chìa nào khác mở được.*

Chứng minh gọn gàng, hai dòng đầu lại đúng. Thế dòng nào hỏng? Alice không nói gì. Cô lấy trên bàn thợ một phôi chìa chưa giũa và một chiếc giũa, rồi đặt cả hai cạnh tờ giấy. Dòng $3$ nói về *mọi* chiếc chìa khác, còn dòng $2$ chỉ nói về những chiếc tình cờ treo trong tiệm. Chiếc chìa mà ông khách sợ thì đang treo trong bếp nhà ai đó. Có khi mai người ta mới giũa nó.

![Hình 2. Mỗi ô là một kiểu răng. Oliver đã gạch 20 ô và cầm trong tay kiểu mở được. Còn 43 ô trống là những kiểu mà cậu chẳng biết gì.](figs/02-vi.svg)

Trong $64$ kiểu cậu đã thử $21$, còn lại $43$. Giũa nốt chừng ấy chiếc cũng được. Khi đó chứng minh sẽ đầy đủ, vì $64$ không phải là vô tận, chỉ có điều hộp bánh sẽ phải lắp thêm bánh xe. Nhưng không có đường nào ngắn hơn ư? Và gặp các con số, vốn chẳng bao giờ hết, thì làm thế nào?

## Cứ cho là có hai

Cách của Alice thoạt nghe như chuyện ngược đời. Để cho thấy không có hai chiếc, cô bắt đầu bằng hai chiếc.

Giả sử có người giữ một chiếc chìa mở được cửa số $7$. Ta gọi nó là $b$. Và giả sử có người giữ một chiếc chìa mở được cửa số $7$, ta gọi nó là $c$. Có thể đó là hai chiếc. Cũng có thể chỉ là một chiếc được gọi bằng hai cái tên. Ta không biết, và ngoài ra ta cũng không biết gì hết, không biết chúng treo ở đâu, không biết ai giũa. Ổ khóa nói gì? Răng thứ nhất của $b$ cao $3$, vì ổ khóa đòi thế. Răng thứ nhất của $c$ cũng cao $3$, vì cùng lý do ấy. Răng thứ hai của cả hai đều cao $1$. Răng thứ ba của cả hai đều cao $4$. Vậy $b$ và $c$ cùng một kiểu răng. Chúng là một chiếc chìa mang hai cái tên.

![Hình 3. Hai chiếc chìa b và c, chỉ biết là chúng mở được cửa số 7. Ổ khóa định sẵn từng răng, và so từng răng một thì hai chiếc giống hệt nhau.](figs/03-vi.svg)

Chứng minh chỉ có thế, và chẳng ai phải bê chiếc chìa nào đi đâu. Nó nói được cả về chiếc chìa trong bếp nhà người ta lẫn chiếc ngày mai mới giũa, vì $b$ và $c$ là **tùy ý**. Lúc đầu ta không hề cho rằng chúng bằng nhau. Điều ấy tự hiện ra ở cuối.

Còn một cách thứ hai. Ta cũng có thể bắt đầu bằng câu "giả sử $b$ và $c$ *khác nhau*". Khi đó ta phải đi đến một điều không thể xảy ra. Ở đây thì nhanh thôi: hai kiểu răng khác nhau, thế mà ổ khóa lại bắt cả ba răng phải giống nhau.

::: {.verse}
**Hai cái tên**

| Cứ cho là có hai chìa,
| So răng, chiếc nọ chiếc kia khác gì?
| Ba răng khớp cả, lạ chi,
| Thì ra một chiếc mà ghi hai tên.
| Ai còn đi gõ cửa bên,
| Hỏi xem có chiếc nào quên trong nhà?
:::

Mẹo này có chứng minh được cả những điều sai không? Ta thử nó ở cửa số $12$. Nếu $b$ và $c$ đều mở được cửa ấy thì răng thứ hai của cả hai cao $3$, răng thứ ba của cả hai cao $1$. Còn răng thứ nhất? Ổ khóa không kiểm tra. Ta tắc ở đây, và tắc là phải, vì $1$-$3$-$1$ và $2$-$3$-$1$ đều mở được cửa số $12$ mà lại khác nhau.

![Hình 4. Vẫn chứng minh ấy ở cửa số 12. Hai răng khớp nhau, nhưng không ai hỏi đến răng thứ nhất, nên ở đó hai chiếc có thể khác nhau.](figs/04-vi.svg)

## Thư từ và con số

Anh đưa thư mang thư vào tiệm, và anh dỏng tai nghe. Một địa chỉ chính là một lời hứa kiểu này. Phong bì ghi *cửa số 7* thì phải có một cánh cửa mang số ấy, không thì thư quay về. Và không được có hai cửa như thế, không thì anh phải chọn. Số điện thoại, ghế trong rạp hát, tên một tệp trong máy tính đều sống nhờ hai lời hứa ấy.

![Hình 5. Một lá thư gửi nhà số 7 đến ba con phố. Ở phố đầu chẳng ai nhận. Ở phố thứ ba anh đưa thư phải chọn. Chỉ phố ở giữa có một và chỉ một nhà số 7.](figs/05-vi.svg)

Với các con số ta cũng làm như vậy. Có đúng một số nguyên $x$ mà $2x+1=7$ hay không? Lời hứa thứ nhất thì cứ thử là ra: $2\cdot3+1=7$, vậy $3$ là vật chứng. Với lời thứ hai, giả sử $b$ và $c$ đều là nghiệm.

$$\begin{gathered}2b+1=7\quad\text{và}\quad2c+1=7\\2b+1=2c+1\\2b=2c\\b=c\end{gathered}$$

Ở dòng thứ hai, cả hai vế đều bằng $7$. Sau đó ta bớt $1$ ở hai vế, rồi chia đôi. Vậy có một và chỉ một nghiệm. Theo cách của Oliver thì phải thử $4$, rồi $5$, rồi $6$. Không số nào là nghiệm, nhưng sau mỗi số lại có số tiếp theo, và cách ấy không bao giờ xong.

| Phương trình | Miền | Nghiệm | Có một và chỉ một? |
|---|---|---|---|
| $2x+1=7$ | số nguyên | $3$ | phải |
| $x^2=4$ | số nguyên | $-2$ và $2$ | không, có hai |
| $x^2=4$ | số tự nhiên | $2$ | phải |
| $x^2=-1$ | số nguyên | không có | không, chẳng có nghiệm nào |

![Hình 6. Ba phương trình trên các số nguyên. Không có nghiệm, có một nghiệm, có hai nghiệm.](figs/06-vi.svg)

Hai dòng giữa có cùng một phương trình, chỉ khác miền. Vì sao trên các số tự nhiên lại không có nghiệm thứ hai? Ở đây cách thứ hai nhanh hơn. Nếu $b$ và $c$ khác nhau thì có một số bé hơn, chẳng hạn $b$. Khi đó $b\cdot b$ không lớn hơn $b\cdot c$, còn $b\cdot c$ bé hơn $c\cdot c$. Vậy hai bình phương khác nhau, và chúng không thể cùng bằng $4$.

Còn phủ định của "có một và chỉ một" là gì? Đáp vội thì là "không có". Nhưng phủ định ấy có hai cửa vào: không có chiếc nào, **hoặc** có ít nhất hai chiếc khác nhau. Muốn làm hỏng lời hứa thì đi cửa nào cũng được.

## Con đường đã đi

![Hình 7. Cái gì nằm trên cái gì. "Có một và chỉ một" gác lên hai lời hứa, và mỗi lời hứa cần một chứng minh riêng.](figs/07-vi.svg)

Chỉ ra xong cả hai điều, bà Kennax viết được mấy chữ còn thiếu: *Đây là chiếc chìa **duy nhất** của cửa số 7.* Ông khách cảm ơn, gấp tờ giấy lại, rồi nhấc tấm thảm chùi chân lên để cất nó xuống dưới. Dưới tấm thảm có một chiếc chìa nữa. Nó đã gỉ, và răng nó là $3$-$1$-$4$.

Một lúc lâu không ai nói gì. Chứng minh chẳng có lỗi nào. Nó nói về kiểu răng, mà kiểu răng thì chỉ có một. Bao nhiêu miếng đồng mang kiểu răng ấy thì chưa ai nói một lời. Tờ giấy hứa điều ông muốn, hay chỉ hứa điều ghi trên nó? Ông khách lại cắp cái ghế lên. Ông bảo có một văn phòng, ở đó có ô cửa nhỏ và một người đọc kỹ từng dòng. Đưa những tờ giấy như thế này đến đó thì người ta sẽ nói sao?

## Bí mật toán học

> **Tồn tại duy nhất.** $\exists!\,x\,P(x)$ đọc là "tồn tại duy nhất một $x$ sao cho $P(x)$", hay "có đúng một $x$ sao cho $P(x)$". Trong truyện ta nói "có một và chỉ một", và cả ba cách nói là một. Câu này đúng khi tập đúng của $P$ có một và chỉ một phần tử.
>
> **Hai phần.** $\exists!\,x\,P(x)$ có cùng giá trị chân lý với "$\exists x\,P(x)$ và $\forall b\,\forall c\,(P(b)\land P(c)\Rightarrow b=c)$". Phần đầu là **sự tồn tại**: có ít nhất một. Phần sau là **tính duy nhất**: có nhiều nhất một.
>
> **Cách chứng minh.** Tồn tại: đưa ra một vật chứng. Duy nhất: lấy $b$ và $c$ tùy ý thỏa mãn $P(b)$ và $P(c)$, rồi chứng minh $b=c$.
>
> **Phủ định.** $\lnot\,\exists!\,x\,P(x)$ nói: không có $x$ nào thỏa mãn $P(x)$, hoặc có $b\ne c$ mà $P(b)$ và $P(c)$ đều đúng.

Dấu đứng sau $\exists$ là dấu chấm than, và ở đây nó nghĩa là "duy nhất". Không ai quát ai cả. $\exists!\,x\,(2x+1=7)$ đọc là "tồn tại duy nhất một $x$ sao cho hai $x$ cộng một bằng bảy". Mũi tên $\Rightarrow$ đọc là "nếu, thì", như ở Chương 1, còn $b\ne c$ đọc là "$b$ khác $c$".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Có ít nhất một | Chiếc chìa nằm trên quầy | Biết rằng tìm thì sẽ thấy |
| Có nhiều nhất một | Hai cái tên, một chiếc chìa | Biết rằng khỏi phải tìm nữa |
| Chứng minh tính duy nhất | Cứ cho là có hai, rồi so từng răng | Nói được về những chiếc chìa chưa ai thấy |
| Những lần thử hỏng | Hộp bánh đựng 20 chiếc chìa | Nhớ rằng 43 ô vẫn còn trống |
| Chữ "duy nhất" | Cánh cửa số 7 độc nhất trong phố | Chỉ dùng sau khi có cả hai chứng minh |

## Thử nghĩ xem

1. Chứng minh rằng có đúng một số nguyên $x$ mà $5x-2=13$. Hãy viết cả hai phần.
2. Miền là các số nguyên, kể cả số âm. Có đúng một $x$ mà $x^2<1$ hay không? Và có đúng một $x$ mà $x^2<2$ hay không?
3. Có người viết: *Cho $b$ và $c$ là hai số tự nhiên khác nhau với $b^2=b$ và $c^2=c$. Tôi chia cho $b$ và chia cho $c$, được $b=1$ và $c=1$. Vậy chúng bằng nhau, và chỉ có một số như thế.* Hãy thử vài số nhỏ. Bước nào hỏng?

::: {.answers}
**Lời giải.** 1. Tồn tại: $5\cdot3-2=13$. Duy nhất: nếu $5b-2=13$ và $5c-2=13$ thì $5b-2=5c-2$, nên $5b=5c$, nên $b=c$. 2. Câu đầu đúng: chỉ số $0$ có bình phương bé hơn $1$. Câu sau sai: $-1$, $0$ và $1$ đều có bình phương bé hơn $2$. 3. Cả $0$ và $1$ đều có tính chất ấy, vậy có hai số. Bước hỏng là phép chia: không được chia cho $b$ khi $b$ là $0$, mà trước đó chẳng có gì loại trường hợp này.
:::

## Ghi chú lịch sử

**Euclid và điểm thứ hai.** Lấy một đoạn thẳng $AB$, và ở phía trên nó một điểm $C$ cách $A$ và cách $B$ những khoảng cho trước. Cùng phía ấy còn điểm nào khác như thế không? Trong quyển I của bộ *Cơ sở*, mệnh đề 7, Euclid chứng minh là không. Ông đi theo cách thứ hai, cách bắt đầu bằng "khác nhau": giả sử có một điểm $D$ khác. Rồi ông lần theo các góc, cho đến khi có một góc vừa bằng một góc khác vừa lớn hơn hẳn góc ấy, "điều đó là không thể". Ông chỉ vẽ một trong những vị trí có thể của $D$, và người đời sau bổ sung những vị trí còn lại. Ông cần kết quả này ngay ở mệnh đề kế tiếp, về hai tam giác có ba cạnh bằng nhau từng đôi một.

*Nguồn: Euclid, "Elements", quyển I, mệnh đề 7, bản của D. E. Joyce, Clark University.*

**Mười bảy con số cho sẵn.** Mỗi câu đố sudoku là một lời hứa "có một và chỉ một": những con số cho sẵn phải để lại một lời giải và không có lời giải thứ hai. Cần ít nhất bao nhiêu con số cho sẵn? Người ta đã biết nhiều câu đố chỉ có $17$ con số, và nhiều năm liền không ai tìm được câu nào có $16$. Như Oliver đã học được, điều đó chưa chứng minh gì. Năm 2012, Gary McGuire, Bastian Tugemann và Gilles Civario công bố rằng họ đã cho máy tính tìm qua mọi trường hợp và không thấy câu đố nào có $16$. Cuộc tìm kiếm tốn chừng $7{,}1$ triệu giờ máy, chia cho rất nhiều bộ xử lý.

*Nguồn: G. McGuire, B. Tugemann và G. Civario, "There is no 16-Clue Sudoku", 2012, arXiv 1201.0749.*
