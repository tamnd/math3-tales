---
title: Xưởng thực hành trong bếp bà Domgrun
form: 2
quote: "Kim thì tôi tháo rồi. Cứ có người chạy vào giục nồi súp là trễ rồi."
by: "Domgrun, nói về chiếc đồng hồ trong bếp"
---

Hai cây kim của chiếc đồng hồ trong bếp nằm trong ngăn kéo, cạnh mấy cái nút chai. Mặt đồng hồ có mười hai con số thì vẫn còn tốt nên được đem làm khay, to bằng cái bánh xe bò. Sáng hôm sau buổi họp hội, chiếc khay nằm trên bàn lớn. Bên cạnh có mười ba chiếc tách, một cuộn dây buộc bánh, hai cái khuôn bánh và hai hũ đậu, một hũ trắng, một hũ đỏ. Bà Domgrun bảo ghế thì còn có khi chiều khách, chứ tách thì chẳng chiều ý ai. Ai ghé vào cũng được thử.

## Phòng thí nghiệm

### 1. Nối dây giữa các tách

Đặt lên mỗi con số của mặt đồng hồ một chiếc tách. Chiếc thứ mười ba là tách $0$, đứng bên cạnh. Vậy là ta có một chiếc bàn mười ba chỗ. Bây giờ chọn một số nhân, ví dụ $5$. Từ mỗi tách $k$ kéo một sợi dây đến tách $5k$, cứ quá $13$ thì bớt $13$: từ $1$ đến $5$, từ $5$ đến $25-13=12$, từ $12$ đến $60-52=8$, và từ $8$ đến $40-39=1$. Đến đây dây về lại chỗ bắt đầu, và bốn chiếc tách được buộc với nhau thành một vòng dây. Tách $0$ không nối với tách nào khác, vì $5\cdot0=0$.

::: {.play #cup-strings}
![](figs/01-vi.svg)

**Có làm được một vòng dây gồm năm chiếc tách không?** Số nhân $5$ cho các vòng bốn tách. Thử đoán trước xem: nên chọn số nhân nào khác? Rồi chọn số ấy, ở đây hoặc trên giấy, và đếm số tách của một vòng.

Không có máy thì làm trên giấy. Vẽ một mặt đồng hồ và chọn một số nhân từ $1$ đến $12$. Bắt đầu ở số $1$, nhân lên, cứ quá mười ba thì bớt mười ba, rồi kẻ một đường đến con số vừa tìm được, cứ thế cho đến khi về lại số $1$. Sau đó bắt đầu lại ở một con số chưa có đường nào.
:::

Đoán xong rồi hãy đọc tiếp.

| Số nhân | Số tách trong mỗi vòng dây | Số vòng dây |
|---|---:|---:|
| 1 | 1 | 12 |
| 12 | 2 | 6 |
| 3, 9 | 3 | 4 |
| 5, 8 | 4 | 3 |
| 4, 10 | 6 | 2 |
| 2, 6, 7, 11 | 12 | 1 |

Không có vòng nào gồm năm tách, và với cùng một số nhân thì các vòng luôn dài bằng nhau. Số nhân $5$ cho ta thấy lý do. Vòng đầu của số này là $1,5,12,8$. Nhân cả bốn số với $2$, ta được $2,10,11,3$. Đây cũng là một vòng dây, vì ở đó tách sau vẫn gấp $5$ lần tách trước. Vòng này cũng có bốn tách khác nhau, vì với mười ba chỗ thì phép nhân với $2$ gỡ lại được. Vậy mỗi vòng dây là một bản sao của vòng đi qua tách $1$. Mười hai chiếc tách được chia thành những vòng bằng nhau, nên số tách trong một vòng phải là ước của $12$. Số năm thì không phải.

![Hình 1. Ba số nhân khác trên cùng mặt đồng hồ: sáu vòng hai tách, bốn vòng ba tách, và một vòng đi qua cả mười hai tách.](figs/02-vi.svg)

Nói theo kiểu của hội, vòng dây qua tách $1$ là một nhóm con, các vòng khác là các lớp kề, còn số tách trong một vòng là cấp của số nhân. Đi mười hai bước thì dù ở vòng nào ta cũng đã đi trọn một số vòng. Đó là định lý Fermat nhỏ, $a^{12}\equiv1\pmod{13}$.

### 2. Nho khô trong khuôn bánh

Cần có một cái khuôn nhiều lỗ để nướng bánh nhỏ, không có thì dùng vỉ trứng, hoặc kẻ ô trên giấy. Đặt một quả nho khô vào lỗ ở góc trên bên trái. Rồi đi xuống một hàng, sang phải một cột, và đặt quả tiếp theo. Ra khỏi mép dưới thì đi tiếp từ mép trên. Ra khỏi mép phải thì đi tiếp từ mép trái. Đến lỗ nào đã có nho thì dừng. Bà Domgrun có một khuôn $3$ hàng, mỗi hàng $4$ lỗ, và một khuôn $4$ hàng, mỗi hàng $6$ lỗ. Với khuôn nào thì chiếc bánh nào cũng có nho?

![Hình 2. Các quả nho có đánh số. Ở khuôn nhỏ, cả mười hai lỗ đều có nho. Ở khuôn lớn, đặt xong mười hai quả là về lại góc đầu, và mười hai lỗ vẫn trống.](figs/03-vi.svg)

| Khuôn | Số lỗ | Số quả nho cho đến khi về góc đầu | Số lỗ trống |
|---|---:|---:|---:|
| 3 hàng 4 cột | 12 | 12 | 0 |
| 4 hàng 5 cột | 20 | 20 | 0 |
| 4 hàng 6 cột | 24 | 12 | 12 |
| 6 hàng 9 cột | 54 | 18 | 36 |

Mỗi quả nho có hai địa chỉ: số của quả ấy modulo số hàng, và modulo số cột. Ta về lại góc đầu khi con số là bội của cả hai, và lần đầu tiên chính là bội chung nhỏ nhất. Với $3$ và $4$ thì đó là $12$, nên lỗ nào cũng được dùng. Đây là định lý thặng dư Trung Hoa viết bằng nho khô. Với $4$ và $6$ cũng là $12$, nhưng khuôn có tới $24$ lỗ. Hãy đánh số hàng và cột từ $0$. Ở mỗi bước, cả hàng lẫn cột đều đổi từ chẵn sang lẻ hoặc ngược lại, kể cả lúc ra khỏi mép, vì $4$ và $6$ là số chẵn. Thế nên lỗ nào ở hàng chẵn mà cột lẻ thì không bao giờ có nho. Mấy chiếc bánh ấy bà Domgrun để phần những người không thích nho khô.

### 3. Hạt đậu trên khay xoay

Xếp năm chiếc đĩa nhỏ thành vòng tròn trên một cái khay tròn. Đặt lên mỗi đĩa một hạt đậu, trắng hay đỏ tùy bạn. Có $2^5=32$ cách đặt. Bây giờ xoay khay đi một đĩa, rồi một đĩa nữa, mỗi lần ghi lại hình đang ở trước mặt. Một khay cho được bao nhiêu hình khác nhau?

![Hình 3. Hàng trên: một khay năm đĩa. Có năm hình khác nhau, và lần xoay thứ năm đưa hình đầu trở lại. Hàng dưới: khay bốn đĩa, trắng đỏ xen kẽ. Xoay hai lần là lại như lúc đầu.](figs/04-vi.svg)

Với năm đĩa thì chỉ có hai khả năng. Nếu các hạt đậu cùng một loại thì hình không bao giờ đổi. Còn lại thì được năm hình khác nhau. Các hình của một khay nối nhau thành vòng, giống như những chiếc tách, và cứ xoay năm lần thì hình đầu trở lại. Giả sử hình đầu trở lại lần thứ nhất sau $L$ lần xoay. Từ đó mọi thứ lặp lại, nên hình ấy trở lại sau $L$, $2L$, $3L$ lần xoay, cứ thế, và không vào lúc nào khác. Sau năm lần xoay hình ấy có trở lại, nên $5$ nằm trong dãy số này, và $L$ là ước của $5$. Mà $5$ là số nguyên tố, chỉ có ước là $1$ và $5$. Hai khay chỉ có một loại đậu thì đứng riêng, còn $32-2=30$ hình kia chia thành từng nhóm năm.

| Số đĩa $n$ | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|
| $2^n-2$ | 2 | 6 | 14 | 30 | 62 | 126 |
| Số dư khi chia cho $n$ | 0 | 0 | **2** | 0 | **2** | 0 |

Với bốn đĩa thì còn có vòng chỉ gồm $2$ hình, như trong hàng dưới, nên có nhóm không đủ bốn. Cách chứng minh này cần số đĩa là số nguyên tố, còn số loại đậu thì bao nhiêu cũng được. Với $a$ loại đậu và $p$ chiếc đĩa, ta có $a^p$ hình, trong đó $a$ hình đứng riêng, vậy $p$ là ước của $a^p-a$. Lại là định lý Fermat nhỏ, mà lần này chỉ nhờ đếm hình.

## Câu đố

Ba câu đầu thì đứng cũng làm được. Đến ba câu cuối thì nên ngồi xuống.

1. Chữ số cuối cùng của $7^{2026}$ là chữ số nào?
2. Trên một mẩu giấy có ghi $11!=39\,916\,\blacksquare00$. Ở chỗ ô đen, súp đã rơi trúng một chữ số. Đó là chữ số nào? Bạn không cần nhân. Hãy hỏi số này chia cho chín thì dư bao nhiêu, và nhớ rằng $10\equiv1\pmod9$.
3. Bà Domgrun xếp trứng thành từng hàng ba quả thì thừa một quả. Xếp hàng bốn, hàng năm cũng thừa một quả. Xếp hàng bảy thì vừa hết. Bà có ít nhất bao nhiêu quả trứng?
4. Ở bàn mười một ghế, mỗi người khách lấy số ghế của mình nâng lên lũy thừa bậc ba. Oliver đến ghế $2$. Lúc đầu cậu ngồi ghế nào? Hãy tìm một lũy thừa gỡ lại được lũy thừa bậc ba.
5. Ở bàn chín ghế, hãy nhân tất cả các số khả nghịch với nhau. Làm như vậy ở bàn mười hai ghế. Một bàn cho $-1$, bàn kia cho $1$. Vì sao?
6. Những bàn nào có đúng hai số khả nghịch?
7. Mười bảy chiếc tách xếp thành vòng, dây kéo từ $k$ đến $ak$. Không kể tách $0$, một vòng dây có thể gồm bao nhiêu tách? Hãy tìm một số nhân cho các vòng hai tách và một số nhân cho các vòng bốn tách.
8. $25\cdot25=625$ có tận cùng là $25$. Hãy tìm mọi số từ $0$ đến $999$ mà bình phương có ba chữ số tận cùng là chính số ấy. Dùng $1000=8\cdot125$.
9. Bác Karrdom đánh rơi một lá bài rồi nhặt lên. Từ lúc đó bác tráo cả $52$ lá theo kiểu khác: vẫn chia đôi bộ bài, mỗi nửa $26$ lá, nhưng bây giờ lá trên cùng xuống vị trí thứ hai. Đánh số các vị trí từ $1$ đến $52$. Lá ở vị trí $k$ chuyển đến vị trí $2k$, quá lớn thì bớt đi $53$. Sau bao nhiêu lần tráo thì bộ bài lại như cũ? Bạn chỉ cần tính vài lũy thừa của $2$.

::: {.answers}
**Lời giải.**

1. Modulo $10$, các lũy thừa của $7$ là $7,9,3,1$, rồi lặp lại từ đầu. Vì $2026=506\cdot4+2$ nên chữ số cuối cùng là $9$.
2. Vì $10\equiv1$ nên mỗi số chia cho chín có cùng số dư với tổng các chữ số của số ấy. Trong $11!$ có thừa số $9$, nên số dư là $0$. Các chữ số còn đọc được có tổng là $28$, và bội tiếp theo của chín là $36$. Chữ số bị che là $8$.
3. Số trứng chia cho $60$ dư $1$, vì $60$ là bội chung nhỏ nhất của $3$, $4$ và $5$. Thử $1$, $61$, $121$, cứ thế, xem chia cho bảy dư bao nhiêu. Các số dư là $1,5,2,6,3,0$, vậy đó là số thứ sáu, $301=43\cdot7$.
4. Ghế $7$. Theo định lý Fermat nhỏ, lũy thừa bậc mười của mọi số khác $0$ đều là $1$, nên số mũ được tính modulo $10$. Vì $3\cdot7=21=2\cdot10+1$ nên lũy thừa bậc bảy gỡ lại được lũy thừa bậc ba: $2^7=128\equiv7$. Thử lại: $7^3=343=31\cdot11+2$.
5. Trong tích, mỗi số khả nghịch gặp nghịch đảo của mình và cả hai biến mất. Chỉ còn những số tự gỡ được cho mình. Ở bàn chín ghế, đó là $1$ và $8$, và tích là $8\equiv-1$. Ở bàn mười hai ghế, cả bốn số đều tự gỡ được, và $1\cdot5\cdot7\cdot11=385=32\cdot12+1$.
6. Các bàn $3$, $4$ và $6$ ghế. Số $\varphi(n)$ là tích của các số $\varphi(p^k)=p^{k-1}(p-1)$ ứng với các lũy thừa số nguyên tố hợp thành $n$. Vì thế nếu số nguyên tố $p$ là ước của $n$ thì $p-1$ là ước của $\varphi(n)$, và khi $\varphi(n)=2$, trong $n$ chỉ có thể có các số nguyên tố $2$ và $3$. Nếu $8$ hay $9$ là ước của $n$ thì $\varphi(8)=4$ hay $\varphi(9)=6$ phải là ước của $2$, và điều đó không xảy ra. Còn lại $2,3,4,6,12$, với số các số khả nghịch là $1,2,2,2,4$.
7. Số tách trong một vòng là ước của $16$, tức là $1,2,4,8,16$, và số nào cũng xảy ra thật. Vòng hai tách có được nhờ $16\equiv-1$. Vòng bốn tách có được nhờ $4$, vì $4^2=16\equiv-1$ nên $4^4\equiv1$. Số nhân còn lại cho vòng bốn tách là $13$.
8. Ta cần $x(x-1)\equiv0$ modulo $8$ và modulo $125$. Hai số liền nhau thì nguyên tố cùng nhau, nên một trong hai số phải nhận trọn cả lũy thừa của số nguyên tố. Vậy trên mỗi mặt số, $x$ là $0$ hoặc $1$, và có bốn đáp số. Hai lần $0$ thì được $0$, hai lần $1$ thì được $1$. Muốn có $1$ modulo $125$ và $0$ modulo $8$ thì dò $1,126,251,376$. Chia cho tám, các số này dư $1,6,3,0$, vậy đó là $376$. Muốn có $0$ modulo $125$ và $1$ modulo $8$ thì dò $125,250,375,500,625$. Các số dư là $5,2,7,4,1$, vậy đó là $625$. Thử lại: $376^2=141\,376$ và $625^2=390\,625$.
9. Sau $52$ lần tráo. Ta tìm cấp của $2$ modulo số nguyên tố $53$. Cấp là ước của $52$, nên là $1,2,4,13,26$ hoặc $52$. Ta có $2^4=16$, $2^{13}\equiv30$ và $2^{26}\equiv30^2=900\equiv-1$. Nếu cấp nhỏ hơn $52$ thì cấp phải là ước của $4$ hoặc của $26$, và một trong các lũy thừa ấy phải bằng $1$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải dè chừng |
|---|---|---|
| Một tổng hay một tích đến ghế nào? | Lấy số nào trong lớp đồng dư để tính cũng được | Không được thu gọn số mũ modulo $n$ |
| Khi nào gỡ lại được phép nhân với $a$? | Khi $\gcd(a,n)=1$. Có $\varphi(n)$ số $a$ như thế | Thừa số không gỡ được thì không được giản ước |
| $ax\equiv b\pmod n$ có bao nhiêu nghiệm? | Không có, hoặc có đúng $\gcd(a,n)$ nghiệm | Khi giản ước phải chia cả $n$ |
| Hai mặt số cùng nhau cho biết gì? | Một chỗ duy nhất modulo $mn$ | Chỉ đúng khi $m$ và $n$ nguyên tố cùng nhau |
| Đa thức bậc $d$ có bao nhiêu nghiệm? | Nhiều nhất $d$ | Chỉ đúng khi môđun là số nguyên tố |
| Nghiệm modulo $p$ có nâng lên $p^2$ được không? | Được, và chỉ có một cách, nếu $f'(a)$ khả nghịch | Nếu $f'(a)\equiv0$ thì có $p$ cách hoặc không có cách nào |
| Làm sao đến được một lũy thừa rất lớn? | Bình phương liên tiếp, theo các chữ số nhị phân của số mũ | Lấy số dư ngay sau mỗi phép nhân |
| Sau bao nhiêu bước thì về lại $1$? | Sau số bước bằng cấp của $a$, một ước của $\varphi(n)$ | Không phải ước nào cũng xảy ra |

::: {.verse}
**Đồng hồ không kim**

| Đồng hồ chẳng có kim nào,
| Mười hai chiếc tách xếp vào một vòng.
| Nối dây bà vẫn ngóng trông
| Có vòng năm tách, mà không thấy gì.
| Chia năm chẳng hết, thôi thì
| Cuộn dây, cất tách, ta đi dọn nhà.
| Vòng hai, vòng bốn, vòng ba,
| Mười hai cũng có, chỉ là không năm.
:::

## Cánh cửa tiếp theo

Chiều tối, bà Domgrun đòi lại tách. Alice vẫn giữ bảng ghi các vòng dây, và cô dừng lại ở các số nhân $2$, $6$, $7$ và $11$. Với những số ấy, chỉ một sợi dây là đủ cho cả mặt đồng hồ. Với số $2$, dây đi qua

$$1,2,4,8,3,6,12,11,9,5,10,7$$

rồi về. Như vậy modulo $13$, mọi số từ $1$ đến $12$ đều là lũy thừa của $2$, từ một số mà ra đủ mọi số khác. Ở bàn chín mươi bảy ghế, lọ muối không làm được như thế. Cứ nhân ba mãi, lọ muối mới ghé được nửa số ghế đã quay về chỗ cũ.

Oliver muốn thử các bàn khác, bảy tách trước, tám tách sau. Với bảy tách, số nhân $2$ cho hai vòng dây, còn số $3$ cho một vòng qua tất cả. Với tám tách, cậu chỉ lấy các số khả nghịch $1$, $3$, $5$ và $7$. Chọn số nhân nào thì dây cũng về chỗ cũ sau nhiều nhất hai tách.

![Hình 4. Bảy tách với số nhân 2 và số nhân 3, và bốn số khả nghịch của tám với số nhân 3. Chỉ ở hình giữa mới có một sợi dây qua tất cả.](figs/05-vi.svg)

Bà Domgrun treo mặt đồng hồ lên đinh và cất hai cây kim vào ngăn kéo. Oliver giữ lại một đoạn dây trong túi, vì cậu muốn biết cho rõ. Nếu cứ nhân mãi với cùng một số, ta có ghé đủ mọi chỗ trước khi về đến nhà không? Và có cách nào nhìn con số mà biết, trước khi đi hết cả đường không?
