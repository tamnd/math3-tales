---
title: Hai mặt số nhỏ, một mặt số lớn
form: 2
quote: "Cậu ấy hỏi tôi hôm nay ngày mấy, tôi trả lời là hai và ba. Hình như cậu ấy chỉ mong được ăn sáng."
by: "Giáo sư Abel, trong chiếc áo khoác đi đường"
---

Oliver thức dậy, bụng đói meo, không biết mình đã ngủ bao lâu. Cậu đặt lưng xuống vào sáng ngày $8$, sau một đêm vật lộn với cái trống, định bụng chợp mắt chừng một giờ. Bây giờ nắng chiếu sai hướng, đôi giày bị ai xê đi, và giữa hai chiếc giày có một tấm mạng nhện. Cậu xuống bếp. Trước cửa bếp, Giáo sư Abel đang đứng với chiếc va li, ngước nhìn lên tường.

Ở ngọn tháp này, người ta đếm ngày kể từ bữa tiệc gần nhất, tức là ngày $0$. Chẳng ai ghi chép, vì đã có hai quả chuông giữ việc ấy. Dưới quả chuông thứ nhất có một mặt số nhỏ gồm $3$ vạch, đánh số $0$, $1$, $2$. Dưới quả thứ hai là mặt số có $4$ vạch, từ $0$ đến $3$. Đúng nửa đêm mỗi ngày, cả hai kim cùng nhích một vạch, và sau vạch cuối cùng lại đến vạch $0$.

Lúc này kim thứ nhất chỉ $2$, kim thứ hai chỉ $3$. "Ngày $12$ tôi phải đi rồi," giáo sư nói. "Tôi còn được mấy ngày nữa?" Ngày $12$ thì chắc chắn chưa tới, vì xe ngựa còn chưa đến đón. Nhưng hai mặt số nhỏ như thế làm sao biết được hôm nay là ngày mấy?

## Bốn ngày, ba ngày, một ngày

Alice từ ngoài vườn vào, và cô xét từng mặt số một. Kim thứ nhất chỉ $2$ thì hôm nay là ngày $2$, $5$, $8$ hoặc $11$. Kim thứ hai chỉ $3$ thì hôm nay là ngày $3$, $7$ hoặc $11$. Chỉ có ngày $11$ nằm trong cả hai danh sách. Vậy là còn một ngày nữa, và giáo sư đặt va li xuống. Oliver thì bấm đốt ngón tay xem từ ngày $8$ đến giờ đã mấy bữa tối.

![Hình 1. Hai mặt số trên cửa bếp và những ngày mà mỗi mặt số cho phép. Chỉ ngày 11 được cả hai cho phép.](figs/01-vi.svg)

Theo ký hiệu ở truyện đầu, hai người đang tìm số $x$ sao cho

$$x\equiv2\pmod3,\qquad x\equiv3\pmod4$$

Có một ngày nằm trong cả hai danh sách, biết đâu chỉ là may. Alice kẻ một bảng, ba hàng cho mặt số thứ nhất, bốn cột cho mặt số thứ hai, rồi viết từng ngày vào ô của ngày ấy.

| Mặt số thứ nhất | thứ hai chỉ 0 | thứ hai chỉ 1 | thứ hai chỉ 2 | thứ hai chỉ 3 |
|---|---:|---:|---:|---:|
| chỉ 0 | 0 | 9 | 6 | 3 |
| chỉ 1 | 4 | 1 | 10 | 7 |
| chỉ 2 | 8 | 5 | 2 | 11 |

![Hình 2. Các ngày đi qua bảng. Mỗi ngày xuống một ô và sang phải một ô. Mũi tên sẫm màu đi ra khỏi bảng, và ngày kế tiếp vào lại từ phía đối diện.](figs/02-vi.svg)

Mỗi ô có đúng một ngày. Lý do rất ngắn. Giả sử có hai ngày rơi vào cùng một ô. Khi ấy giữa hai ngày, kim thứ nhất đã đi trọn một số vòng, nên hai ngày cách nhau $3\cdot k$ ngày. Kim thứ hai cũng đi trọn một số vòng, nên $4$ là ước của $3\cdot k$. Mà $3$ và $4$ không có ước chung nào ngoài $1$. Theo quy tắc lần về đầu tiên ở truyện đầu, $4$ phải là ước của $k$, thành ra khoảng cách ấy là bội của $12$. Nhưng trong các ngày từ $0$ đến $11$, chẳng có hai ngày nào cách nhau $12$ ngày. Vậy mười hai ngày cần mười hai ô khác nhau, và bảng có đúng mười hai ô.

Đó là **định lý thặng dư Trung Hoa**. Nếu $m$ và $n$ không có ước chung nào ngoài $1$ thì hai mặt số $m$ vạch và $n$ vạch gộp lại cũng rành ngày như một mặt số $m\cdot n$ vạch.

::: {.verse}
**Hỏi cả hai chiếc**

| Một kim đi hết là ba,
| Kim kia đi bốn mới qua một vòng.
| Hỏi riêng một chiếc, uổng công:
| Bao ngày đã tới, kim không nói gì.
| Hỏi chung cả chiếc này đi,
| Rồi sang chiếc nọ, hãy ghi hai dòng:
| Mười hai ngày đã đi vòng,
| Ngày nào cần hỏi cũng trông rõ ràng.
:::

## Hai ngày trợ giúp

Với $3$ và $4$ thì lập danh sách là tiện. Mặt số lớn hơn thì danh sách dài ra, và ta muốn tính được ngày ấy. Alice để ý tới ngày $4$, khi hai mặt số chỉ $1$ và $0$, và ngày $9$, khi chúng chỉ $0$ và $1$. Chỉ hai ngày này là đủ để tìm ra mọi ngày khác.

Lấy ngày $4$ hai lần. Mặt số thứ nhất khi ấy chỉ $2\cdot1=2$, mặt số thứ hai chỉ $2\cdot0=0$. Lấy ngày $9$ ba lần thì được $0$ trên mặt số thứ nhất và $3$ trên mặt số thứ hai. Cộng lại, hai mặt số chỉ $2$ và $3$, đúng như trên tường. Còn ngày thì là $2\cdot4+3\cdot9=35$. Hơi muộn một chút, nhưng $35$ là $11$ cộng thêm hai vòng mười hai ngày.

![Hình 3. Hai ngày trợ giúp của mặt số 3 và 4. Ngày 4 làm riêng kim thứ nhất rời số 0, ngày 9 làm riêng kim thứ hai rời số 0. Hai lần ngày này cộng ba lần ngày kia thì ra 2 và 3.](figs/03-vi.svg)

Làm được như vậy là vì phép cộng diễn ra riêng trên từng mặt số. Ai đi thêm bốn ngày rồi thêm chín ngày thì đã đẩy mỗi kim đi đúng bằng tổng của hai lần. Và ngày trợ giúp thì lúc nào cũng tìm được. Ngày thứ nhất phải là bội của $4$ để kim thứ hai chỉ $0$. Trong các số $4,8,12$, ta tìm số chia cho $3$ dư $1$. Chắc chắn có một số như thế, vì $4$ khả nghịch modulo $3$: một bội nào đó của $4$ phải đến được $1$.

## Hai mặt số ngoài hành lang

"Trên gác còn một cặp nữa," Oliver nói. "Một cái $4$ vạch, một cái $6$ vạch." Mọi người kéo nhau lên. Hai mặt số đang chỉ $1$ và $2$. Alice đã bắt đầu kẻ bảng.

"Khỏi cần," Oliver nói, miệng vẫn còn miếng bánh. "Có một cái chết máy rồi."

Cậu nói đúng, mà chẳng phải tính gì cả. Nếu số vạch của một mặt số là số chẵn thì sau một số lẻ ngày, kim xuất phát từ $0$ sẽ chỉ một số lẻ. Cả hai mặt số này đều như vậy. Vì thế ngày nào hai kim cũng cùng chỉ số chẵn, hoặc cùng chỉ số lẻ. Khi cả hai quả chuông còn chạy thì không bao giờ có chuyện số $1$ đứng cạnh số $2$.

![Hình 4. Hai mặt số 4 vạch và 6 vạch. Trong hai mươi bốn ô, chỉ mười hai ô có ngày ghé qua. Ô của 1 và 2 bỏ trống, còn ngày 11 nằm ở ô của 3 và 5.](figs/04-vi.svg)

Hai số $4$ và $6$ có ước chung là $2$. Sau $12$ ngày, cả hai kim đã về $0$, vì $12$ là bội của cả hai số, và cuộc đi lại bắt đầu từ đầu dù còn một nửa số ô trống. Số nhỏ nhất lớn hơn $0$ mà là bội của cả hai số gọi là **bội chung nhỏ nhất** của hai số ấy.

Với những mặt số khác, ước chung có thể là $3$, chẳng hạn khi có $6$ vạch và $9$ vạch. Khi ấy hai kim lúc nào cũng cho cùng một số dư khi chia cho $3$. Hai vị trí $1$ và $4$ *khớp nhau* theo ước chung $3$, vì cả hai đều dư $1$. Hai vị trí $1$ và $5$ thì không khớp, nên không ngày nào có cặp ấy.

Nếu hai vị trí khớp nhau thì trong mỗi vòng dài bằng bội chung nhỏ nhất có đúng một ngày như thế. Cứ đếm hai mặt số ngoài hành lang là thấy. Hai ngày rơi vào cùng một ô phải cách nhau ít nhất $12$ ngày, nên mười hai ngày cần mười hai ô. Trong $24$ ô, đúng một nửa có hai vị trí khớp nhau, tức là mười hai ô. Vậy ô nào khớp cũng có ngày ghé, và không ô nào có hai ngày. Với cặp $3$ và $5$, đó là ngày $11$.

## Cuốn sổ ghi tên khách

Giáo sư còn muốn biết thêm một chuyện. Ông từng ở ngọn tháp này một lần, và ông tìm thấy tên mình trong cuốn sổ khách ngày xưa. Hồi ấy tháp còn đủ bốn quả chuông, với các mặt số $3$, $4$, $5$ và $7$ vạch, và cạnh mỗi cái tên có ghi bốn con số nhỏ. Cạnh tên ông là $2,1,0,6$.

Các số $3,4,5,7$ đôi một nguyên tố cùng nhau. Vì vậy bốn mặt số gộp lại đếm được $3\cdot4\cdot5\cdot7=420$ ngày, và mỗi mặt số có một ngày trợ giúp. Với mặt số đầu, Alice lấy tích của ba số còn lại, $4\cdot5\cdot7=140$. Số này chia cho $3$ dư $2$, nên cô nhân đôi lên, và $280$ thì dư $1$. Với mặt số thứ hai, $3\cdot5\cdot7=105$ chia cho $4$ dư $1$ ngay. Với mặt số thứ ba, $3\cdot4\cdot7=84$ chia cho $5$ dư $4$, nên bốn lần số ấy, tức $336$, dư $1$. Với mặt số cuối, $3\cdot4\cdot5=60$ chia cho $7$ dư $4$, nên hai lần số ấy, tức $120$, dư $1$.

| Mặt số | 3 | 4 | 5 | 7 |
|---|---:|---:|---:|---:|
| Ngày trợ giúp | 280 | 105 | 336 | 120 |
| Số ghi trong sổ | 2 | 1 | 0 | 6 |
| Phần góp vào | 560 | 105 | 0 | 720 |

![Hình 5. Bốn mặt số trong cuốn sổ. Phải sau 420 ngày tất cả mới lặp lại.](figs/05-vi.svg)

Tổng là $1385=3\cdot420+125$. Vậy ông đã tới đây vào ngày $125$, theo cách đếm hồi đó. "Hoặc là ngày $545$," ông nói, và điều đó cũng đúng. Cứ sau $420$ ngày thì cả bốn kim lại ở đúng chỗ cũ, và cuốn sổ không phân biệt được ngày này với ngày kia. "Tôi nhớ hôm ấy có bánh mận. Chắc cái đó chẳng giúp được gì."

Khi phải tính với những số nguyên rất lớn, máy tính đôi khi cũng làm theo cách này. Máy chỉ giữ số dư theo vài số nguyên tố nhỏ, tính riêng theo từng số nguyên tố, rồi đến cuối mới ghép thành đáp số. Nếu biết trước đáp số nhỏ hơn tích của các số nguyên tố ấy thì chỉ có một số khớp.

## Dòng chữ dưới tên ông

Ngày ấy, dưới tên mình, giáo sư đã viết dở một dòng chữ nhỏ: *với 15, những số nào tự gỡ lại chính mình?* Sau đó là $1$ và $14$, rồi đến một vết mực loang. "Lúc ấy xe ngựa tới," ông nói.

Số như thế có $x\cdot x\equiv1$. Alice nhìn hai mặt số $3$ vạch và $5$ vạch, và nhận ra phép nhân cũng diễn ra riêng trên từng mặt số. Vị trí của một tích chỉ phụ thuộc vào vị trí của các thừa số, đó là góc nhỏ của mẻ bánh trong truyện đầu tiên. Thế nên một câu hỏi về $15$ tách ra thành một câu hỏi về $3$ và một câu hỏi về $5$.

Trên mặt số ba vạch, $x^2\equiv1$ đúng với $1$ và $2$. Trên mặt số năm vạch thì đúng với $1$ và $4$. Mỗi số bên này ghép được với mỗi số bên kia, thành ra có bốn ô. Giáo sư cầm bút chì, viết $4$ và $11$ đè lên vết mực.

![Hình 6. Các số từ 0 đến 14 trong bảng của 3 và 5. Tám số khả nghịch được tô màu. Bốn số có khoanh tròn có bình phương bằng 1.](figs/06-vi.svg)

Đếm các số khả nghịch cũng làm như vậy. Số nào gỡ được một số với $15$ thì cũng gỡ được trên cả hai mặt số, vì khi ấy tích cho $1$ và $1$. Ngược lại, nếu mỗi vị trí đều có số gỡ riêng thì bảng ghép hai số gỡ ấy thành một số, và số này gỡ được với $15$. Vậy chỉ cần đếm các cặp vị trí gỡ lại được. Mặt số ba vạch có $2$ vị trí tốt, mặt số năm vạch có $4$, vậy có $2\cdot4=8$ số khả nghịch. Ký hiệu $\varphi(n)$ là số các số khả nghịch, thì $\varphi(mn)=\varphi(m)\varphi(n)$ nếu $m$ và $n$ nguyên tố cùng nhau. Bỏ điều kiện ấy thì sai: $\varphi(8)=4$, còn $\varphi(2)\varphi(4)=1\cdot2=2$.

## Con đường đã đi

![Hình 7. Từ hai mặt số đến việc tính riêng trên từng mặt số.](figs/07-vi.svg)

Lúc ấy là tối ngày $11$. Giáo sư còn kịp ở lại ăn tối, và Oliver ăn bù cho cả ngày $8$, ngày $9$ và ngày $10$.

::: {.verse}
**Chỉ một giờ thôi**

| Sáng ngày tám, cậu bảo:
| "Tớ chợp mắt một giờ."
| Ba bữa tối đi qua,
| Cậu còn đang nằm mơ.
|
| Đêm đêm trên cửa bếp
| Hai kim vẫn nhích dần.
| Cậu ngủ, kim vẫn đếm,
| Đêm nào cũng một lần.
:::

Trong bữa ăn, có một điều cứ làm Alice băn khoăn. Ở trường, một phương trình có $x^2$ thì có hai nghiệm, hoặc một, hoặc không có nghiệm nào. Thế mà với $15$ cô tìm được tận bốn: $1$, $4$, $11$ và $14$, số nào cũng đúng. Liệu có quy tắc nào cho biết một phương trình có thể có nhiều nhất bao nhiêu nghiệm không?

## Bí mật toán học

> **Định lý thặng dư Trung Hoa.** Cho $\gcd(m,n)=1$. Với mọi $a$ và $b$, hệ $x\equiv a\pmod m$, $x\equiv b\pmod n$ có đúng một nghiệm modulo $mn$.
>
> **Các số trợ giúp.** Nếu $e\equiv1\pmod m$, $e\equiv0\pmod n$ và $f\equiv0\pmod m$, $f\equiv1\pmod n$ thì $x\equiv ae+bf\pmod{mn}$.
>
> **Nhiều mặt số.** Điều trên cũng đúng với nhiều môđun, nếu các môđun ấy đôi một nguyên tố cùng nhau.
>
> **Có ước chung.** Đặt $d=\gcd(m,n)$. Hệ có nghiệm khi và chỉ khi $a\equiv b\pmod d$. Khi đó nghiệm là một lớp modulo bội chung nhỏ nhất của $m$ và $n$.
>
> **Riêng từng mặt số.** Cho $\gcd(m,n)=1$. Ánh xạ $x\mapsto(x\bmod m,\ x\bmod n)$ giữ nguyên tổng, tích và tính khả nghịch. Vì thế $\varphi(mn)=\varphi(m)\varphi(n)$. Nếu $N(k)$ là số nghiệm modulo $k$ của một phương trình như $x^2\equiv1$ thì $N(mn)=N(m)N(n)$.

Cách đọc các ký hiệu: $x\bmod m$ là số dư khi chia $x$ cho $m$. Mũi tên $\mapsto$ đọc là "ứng với", và cặp số đứng sau là ô trong bảng. Một ánh xạ đưa các phần tử khác nhau của tập hợp này tới các phần tử khác nhau của tập hợp kia mà không bỏ sót phần tử nào thì gọi là một *song ánh*. Vì song ánh ở đây còn giữ nguyên tổng và tích nên hai bên là cùng một vành, chỉ khác cách viết.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Định lý thặng dư Trung Hoa | Mười hai ngày trong mười hai ô | Ghép hai số dư thành một số |
| Các số trợ giúp | Ngày 4 và ngày 9 | Tính ra nghiệm mà không phải dò |
| Mặt số có ước chung | Số 1 cạnh số 2 ngoài hành lang | Nhận ra một chiếc đồng hồ đã chết |
| Bội chung nhỏ nhất | Ngày 125 hay ngày 545 | Biết sau bao lâu mọi thứ lặp lại |
| Riêng từng mặt số | Bảng của 3 và 5 | Tách câu hỏi về 15 thành hai câu nhỏ |

## Thử nghĩ xem

1. Hai mặt số $4$ vạch và $5$ vạch đang chỉ $3$ và $2$. Tìm ngày nhỏ hơn $20$, trước hết bằng danh sách, sau đó bằng hai số trợ giúp $5$ và $16$.
2. Một ngọn đèn có hai mặt số $6$ vạch và $10$ vạch. Chúng có thể chỉ $1$ và $4$ không? Có thể chỉ $1$ và $3$ không, và vào những ngày nào?
3. Có bao nhiêu số $x$ từ $0$ đến $20$ thỏa mãn $x^2\equiv1\pmod{21}$? Hãy tìm chúng.

::: {.answers}
**Lời giải.** 1. Hai danh sách là $3,7,11,15,19$ và $2,7,12,17$, vậy đó là ngày $7$. Dùng số trợ giúp: $3\cdot5+2\cdot16=47=2\cdot20+7$. 2. Hai số $6$ và $10$ có ước chung là $2$, nên hai kim phải cùng chỉ số chẵn hoặc cùng chỉ số lẻ. Cặp $1$ và $4$ không bao giờ xảy ra. Cặp $1$ và $3$ xảy ra vào ngày $13$, rồi cứ $30$ ngày lại có một lần, vì $30$ là bội chung nhỏ nhất. 3. Trên mặt số ba vạch, nghiệm là $1$ và $2$, trên mặt số bảy vạch là $1$ và $6$. Vậy có bốn số: $1$, $8$, $13$ và $20$.
:::

## Ghi chú lịch sử

**Một số đồ vật chưa biết bao nhiêu.** Bài toán kiểu này xưa nhất mà ta biết là bài 26 trong chương ba một cuốn sách của tác giả Trung Hoa Tôn Tử (Sun Zi), không phải Tôn Tử viết *Binh pháp*. Có một số đồ vật, đếm từng ba cái thì thừa $2$, đếm từng năm cái thì thừa $3$, đếm từng bảy cái thì thừa $2$. Hỏi có bao nhiêu? Đáp số trong sách là $23$, kèm cả quy tắc: cứ mỗi cái thừa thì lấy $70$, $21$ và $15$, cộng lại rồi trừ đi các bội của $105$. Ba số ấy chính là các số trợ giúp của $3$, $5$ và $7$. Về bản thân ông thì không ai biết gì, và các nhà sử học cũng chưa nhất trí ông sống vào thế kỷ nào.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Sun Zi", MacTutor History of Mathematics Archive.*

**Học từ những người làm lịch.** Năm 1247, Tần Cửu Thiều (Qin Jiushao) đưa ra một phương pháp cho bao nhiêu mặt số cũng được, kể cả khi số vạch của chúng có ước chung. Ông viết cuốn sách trong thời gian để tang mẹ. Có người cùng thời bảo ông hung dữ như hổ như sói. Vậy mà ông không hề nhận phương pháp ấy là của mình. Ông viết rằng đã học được từ các chuyên gia làm lịch ở cơ quan thiên văn tại Hàng Châu, và nói thêm rằng họ dùng quy tắc ấy mà không hiểu vì sao. Vậy ở đây cũng có người muốn đếm ngày.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Qin Jiushao", MacTutor History of Mathematics Archive.*
